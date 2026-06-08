# src/app/api/v1/endpoints/media.py
import mimetypes
import os
import re
import uuid
from pathlib import Path
from typing import List, Optional, Tuple

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.api.v1.endpoints.auth import get_current_user
from app.crud import media as media_crud
from app.models.media import MediaAsset
from app.schemas import media as media_schemas

router = APIRouter()

# Store files in the same /static directory that app.main mounts.
# media.py is src/app/api/v1/endpoints/media.py, so parents[3] is src/app.
APP_DIR = Path(__file__).resolve().parents[3]
UPLOAD_DIR = APP_DIR / "static" / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_MIME_TYPES = {
    "image/jpeg",
    "image/png",
    "image/gif",
    "image/webp",
    "image/svg+xml",
    "application/pdf",
    "application/msword",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "video/mp4",
    "audio/mpeg",
}

FALLBACK_EXTENSION_MIME_TYPES = {
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".gif": "image/gif",
    ".webp": "image/webp",
    ".svg": "image/svg+xml",
    ".pdf": "application/pdf",
    ".doc": "application/msword",
    ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ".mp4": "video/mp4",
    ".mp3": "audio/mpeg",
}


def _clean_alt_text(filename: str) -> str:
    stem = Path(filename).stem
    stem = stem.replace("-", " ").replace("_", " ")
    stem = re.sub(r"\s+", " ", stem).strip()
    return stem.title() or "Media Asset"


def _safe_extension(filename: str) -> str:
    suffix = Path(filename or "").suffix.lower()
    return suffix if suffix else ""


def _detect_mime_type(file: UploadFile, original_filename: str) -> str:
    content_type = file.content_type

    if content_type and content_type != "application/octet-stream":
        return content_type

    guessed, _ = mimetypes.guess_type(original_filename)
    if guessed:
        return guessed

    return FALLBACK_EXTENSION_MIME_TYPES.get(_safe_extension(original_filename), "application/octet-stream")


def _extract_image_dimensions(path: Path, mime_type: str) -> Tuple[Optional[int], Optional[int]]:
    if not mime_type.startswith("image/") or mime_type == "image/svg+xml":
        return None, None

    try:
        from PIL import Image

        with Image.open(path) as image:
            return int(image.width), int(image.height)
    except Exception:
        return None, None


async def create_media_asset_from_upload_file(
    *,
    file: UploadFile,
    db: AsyncSession,
    uploader_id: Optional[uuid.UUID] = None,
    alt_text: Optional[str] = None,
) -> MediaAsset:
    """
    Shared upload helper used by both the public API endpoint and SQLAdmin.

    It saves the raw file, detects MIME/type/size/dimensions, builds the public
    file URL, and creates the media_assets database row automatically.
    """
    original_filename = file.filename or "unnamed_file"
    mime_type = _detect_mime_type(file, original_filename)

    if mime_type not in ALLOWED_MIME_TYPES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"The selected file type '{mime_type}' is not supported on this platform.",
        )

    file_extension = _safe_extension(original_filename)
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    target_destination_path = UPLOAD_DIR / unique_filename

    file_size = 0

    try:
        with target_destination_path.open("wb") as buffer:
            while chunk := await file.read(1024 * 1024):
                file_size += len(chunk)
                buffer.write(chunk)
    except Exception as io_error:
        if target_destination_path.exists():
            target_destination_path.unlink()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred writing the system asset payload to disk: {str(io_error)}",
        )

    width, height = _extract_image_dimensions(target_destination_path, mime_type)
    virtual_file_url = f"/static/uploads/{unique_filename}"

    asset_create_payload = media_schemas.MediaAssetCreate(
        file_name=unique_filename,
        original_name=original_filename,
        file_url=virtual_file_url,
        storage_provider="local",
        mime_type=mime_type,
        file_size=file_size,
        width=width,
        height=height,
        alt_text=alt_text or _clean_alt_text(original_filename),
        metadata_json={
            "source": "upload",
            "original_extension": file_extension,
        },
    )

    return await media_crud.media.create_asset(db, obj_in=asset_create_payload, uploader_id=uploader_id)


@router.post("/upload", response_model=media_schemas.MediaAssetResponse, status_code=status.HTTP_201_CREATED)
async def upload_single_file(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Upload a media file and automatically create its media_assets record.
    """
    return await create_media_asset_from_upload_file(
        file=file,
        db=db,
        uploader_id=current_user.id,
    )


@router.get("/my-gallery", response_model=List[media_schemas.MediaAssetResponse])
async def retrieve_user_media_gallery(
    skip: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Fetch media uploaded by the current user.
    """
    return await media_crud.media.get_by_uploader(db, uploader_id=current_user.id, skip=skip, limit=limit)


def _role_names(user) -> set[str]:
    names: set[str] = set()

    for role in getattr(user, "roles", []) or []:
        for attr in ("name", "slug"):
            value = getattr(role, attr, None)
            if value:
                names.add(str(value).strip().lower())

    direct_role = getattr(user, "role", None)
    if direct_role:
        names.add(str(direct_role).strip().lower())

    return names


@router.delete("/{asset_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_media_asset(
    asset_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """
    Delete a media asset row and its local file.
    """
    asset_record = await media_crud.media.get(db, id=asset_id)
    if not asset_record:
        raise HTTPException(status_code=404, detail="The target file registry tracking reference was not found.")

    allowed_roles = {"admin", "superadmin", "super_admin", "staff", "employee", "manager"}
    if asset_record.uploaded_by != current_user.id and _role_names(current_user).isdisjoint(allowed_roles):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: you do not have permission to delete this media asset.",
        )

    local_file_path = UPLOAD_DIR / asset_record.file_name
    if local_file_path.exists():
        local_file_path.unlink()

    await media_crud.media.remove(db, id=asset_id)
    return None
