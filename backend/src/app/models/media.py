# src/app/models/media.py
import uuid
from datetime import datetime
from typing import Optional
from sqlalchemy import String, DateTime, ForeignKey, Integer, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base


class MediaAsset(Base):
    """
    Centralized store registering uploads, document keys, and imagery assets.
    """
    __tablename__ = "media_assets"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    file_name: Mapped[str] = mapped_column(String(255), nullable=False)
    original_name: Mapped[str] = mapped_column(String(255), nullable=False)
    file_url: Mapped[str] = mapped_column(String(512), nullable=False)
    storage_provider: Mapped[str] = mapped_column(String(50), default="local")  # local, s3, cloudinary

    mime_type: Mapped[str] = mapped_column(String(100), nullable=False)
    file_size: Mapped[int] = mapped_column(Integer, nullable=False)

    # Dimensional metrics for visual components
    width: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    height: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    duration_seconds: Mapped[Optional[float]] = mapped_column(nullable=True)

    alt_text: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)

    # Cross-dialect JSON mapping definition for variable dynamic nested properties
    metadata_json: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)

    uploaded_by: Mapped[Optional[uuid.UUID]] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relationships
    uploader = relationship("User", back_populates="media_assets")

    @property
    def display_name(self) -> str:
        """Human-readable label used by admin dropdowns instead of UUIDs."""
        return self.original_name or self.file_name or str(self.id)

    def __str__(self) -> str:
        return self.display_name

    def __repr__(self) -> str:
        return f"<MediaAsset name='{self.display_name}'>"
