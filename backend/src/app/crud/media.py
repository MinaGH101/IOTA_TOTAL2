# src/app/crud/media.py
from typing import List, Optional
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.crud.base import CRUDBase
from app.models.media import MediaAsset
from app.schemas.media import MediaAssetCreate, MediaAssetUpdate


class CRUDMedia(CRUDBase[MediaAsset, MediaAssetCreate, MediaAssetUpdate]):
    """
    Database persistence driver tracking binary storage files, 
    EXIF parameters, and localized asset directories.
    """

    async def create_asset(
        self, db: AsyncSession, *, obj_in: MediaAssetCreate, uploader_id: Optional[UUID] = None
    ) -> MediaAsset:
        """
        Creates a tracking record for a uploaded file asset.
        Binds the primary key identity of the active session operator as the uploader.
        """
        obj_data = obj_in.model_dump()
        
        db_obj = MediaAsset(
            file_name=obj_data["file_name"],
            original_name=obj_data["original_name"],
            file_url=obj_data["file_url"],
            storage_provider=obj_data["storage_provider"],
            mime_type=obj_data["mime_type"],
            file_size=obj_data["file_size"],
            width=obj_data.get("width"),
            height=obj_data.get("height"),
            duration_seconds=obj_data.get("duration_seconds"),
            alt_text=obj_data.get("alt_text"),
            metadata_json=obj_data.get("metadata_json"),
            uploaded_by=uploader_id
        )
        
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def get_by_uploader(
        self, db: AsyncSession, *, uploader_id: UUID, skip: int = 0, limit: int = 50
    ) -> List[MediaAsset]:
        """
        Retrieves all media rows bound to a specific user account id.
        Used to render a personal file gallery layout on the React client side.
        """
        query = (
            select(MediaAsset)
            .where(MediaAsset.uploaded_by == uploader_id)
            .order_by(MediaAsset.created_at.desc())
            .offset(skip)
            .limit(limit)
        )
        result = await db.execute(query)
        return result.scalars().all()


# Instantiate a singleton controller instance for application wide usage
media = CRUDMedia(MediaAsset)
