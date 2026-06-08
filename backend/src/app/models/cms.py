# src/app/models/cms.py
import uuid
from datetime import datetime
from typing import Optional, List, Dict, Any
from sqlalchemy import String, Text, Boolean, DateTime, ForeignKey, Index
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base


class iotaService(Base):
    """
    iota Services Showcase Table.
    Enables fully dynamic addition, modification, and management of business services 
    offered by the iota, complete with custom layout configurations.
    """
    __tablename__ = "iota_services"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    summary: Mapped[str] = mapped_column(String(500), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    
    # UI Styling handles (e.g., 'fa-laptop-code', 'heroicons/outline/academic-cap')
    icon_identifier: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    
    # Media mapping
    cover_image_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("media_assets.id", ondelete="SET NULL"), nullable=True
    )
    
    # Dynamic flexible attributes
    # features structure example: [{"title": "High Performance", "desc": "Built with speed in mind"}]
    features: Mapped[Optional[List[Dict[str, Any]]]] = mapped_column(JSONB, default=list, nullable=True)
    content_blocks: Mapped[Optional[List[Dict[str, Any]]]] = mapped_column(JSONB, default=list, nullable=True)
    seo_metadata: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSONB, default=dict, nullable=True)
    
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    sort_order: Mapped[int] = mapped_column(Boolean, default=0, nullable=False)
    
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    cover_image = relationship("MediaAsset", foreign_keys=[cover_image_id], lazy="selectin")

    def __repr__(self) -> str:
        return f"<iotaService name='{self.name}' slug='{self.slug}'>"


class Article(Base):
    """
    Corporate Blog and Thought Leadership Content Table.
    Supports categorized rich-text components via structured JSON content blocks.
    """
    __tablename__ = "articles"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    summary: Mapped[str] = mapped_column(String(500), nullable=False)
    category: Mapped[str] = mapped_column(String(100), default="General", index=True, nullable=False)
    
    # Core Content Fields
    author_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="RESTRICT"), index=True, nullable=False
    )
    cover_image_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("media_assets.id", ondelete="SET NULL"), nullable=True
    )
    
    # Advanced Dynamic Structure Layout Blocks & SEO Tracking properties
    content_blocks: Mapped[Optional[List[Dict[str, Any]]]] = mapped_column(JSONB, default=list, nullable=True)
    seo_metadata: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSONB, default=dict, nullable=True)
    tags: Mapped[Optional[List[str]]] = mapped_column(JSONB, default=list, nullable=True)
    
    # Publishing Workflows
    status: Mapped[str] = mapped_column(String(50), default="draft", index=True, nullable=False) # 'draft', 'scheduled', 'published'
    is_published: Mapped[bool] = mapped_column(Boolean, default=True, index=True, nullable=False)
    published_at: Mapped[Optional[datetime]] = mapped_column(DateTime, index=True, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    author = relationship("User", foreign_keys=[author_id], lazy="selectin")
    cover_image = relationship("MediaAsset", foreign_keys=[cover_image_id], lazy="selectin")

    def __repr__(self) -> str:
        return f"<Article title='{self.title}' status='{self.status}'>"


class NewsItem(Base):
    """
    Official iota Announcements, Events, and Press Releases Table.
    """
    __tablename__ = "news_items"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    summary: Mapped[str] = mapped_column(String(500), nullable=False)
    
    cover_image_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("media_assets.id", ondelete="SET NULL"), nullable=True
    )
    
    # Extended Rich Layout Structure Containers
    content_blocks: Mapped[Optional[List[Dict[str, Any]]]] = mapped_column(JSONB, default=list, nullable=True)
    seo_metadata: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSONB, default=dict, nullable=True)
    
    # Configuration metadata properties
    is_breaking_news: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    is_published: Mapped[bool] = mapped_column(Boolean, default=True, index=True, nullable=False)
    
    published_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    cover_image = relationship("MediaAsset", foreign_keys=[cover_image_id], lazy="selectin")

    def __repr__(self) -> str:
        return f"<NewsItem title='{self.title}' is_published={self.is_published}>"