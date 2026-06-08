# src/app/schemas/media.py

from datetime import datetime
from typing import Any, Dict, Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class MediaAssetBase(BaseModel):
    alt_text: Optional[str] = Field(
        None,
        max_length=255,
        description="SEO optimized descriptive text for images",
    )


class MediaAssetCreate(MediaAssetBase):
    file_name: str = Field(..., max_length=255)
    original_name: str = Field(..., max_length=255)
    file_url: str = Field(..., max_length=512)
    storage_provider: str = Field(
        "local",
        max_length=50,
        description="Storage driver identifier e.g., local, s3, gcs",
    )
    mime_type: str = Field(..., max_length=100)
    file_size: int = Field(..., description="File size measured in bytes")

    width: Optional[int] = None
    height: Optional[int] = None
    duration_seconds: Optional[float] = None

    # IMPORTANT:
    # The SQLAlchemy model field is metadata_json, not metadata.
    # Do not alias this to "metadata" for validation, because SQLAlchemy has
    # a reserved .metadata attribute that returns MetaData().
    metadata_json: Optional[Dict[str, Any]] = Field(default_factory=dict)


class MediaAssetUpdate(BaseModel):
    alt_text: Optional[str] = Field(None, max_length=255)


class MediaAssetResponse(MediaAssetBase):
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True,
    )

    id: UUID
    file_name: str
    original_name: str
    file_url: str
    storage_provider: str
    mime_type: str
    file_size: int

    width: Optional[int] = None
    height: Optional[int] = None
    duration_seconds: Optional[float] = None

    # This reads from model.metadata_json.
    # It serializes as "metadata" in the API response.
    metadata_json: Optional[Dict[str, Any]] = Field(
        default_factory=dict,
        serialization_alias="metadata",
    )

    uploaded_by: Optional[UUID] = None
    created_at: datetime
