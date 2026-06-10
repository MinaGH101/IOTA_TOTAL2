# src/app/schemas/cms.py

from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import UUID

from pydantic import BaseModel, Field, field_validator

from app.schemas.media import MediaAssetResponse


# =====================================================================
# COMMONLY SHARED SCHEMAS
# =====================================================================

class SEOMetadataSchema(BaseModel):
    meta_title: Optional[str] = Field(None, max_length=150)
    meta_description: Optional[str] = Field(None, max_length=300)
    meta_keywords: Optional[List[str]] = Field(default_factory=list)
    og_image_url: Optional[str] = None


class CMSListNormalizerMixin(BaseModel):
    """
    Normalizes old/bad JSON values from the database/admin panel.

    Some rows may contain:
    - content_blocks = {}
    - tags = {}
    - features = {}

    But the API response schemas require lists.
    """

    @field_validator("content_blocks", "tags", "features", mode="before", check_fields=False)
    @classmethod
    def normalize_list_fields(cls, value):
        if value is None:
            return []

        if value == {}:
            return []

        if isinstance(value, dict):
            for key in ("blocks", "items", "data", "values"):
                nested = value.get(key)
                if isinstance(nested, list):
                    return nested
            return []

        if isinstance(value, list):
            return value

        return []


# =====================================================================
# 1. IOTA SERVICES SCHEMAS
# =====================================================================

class ServiceFeatureSchema(BaseModel):
    title: str = Field(..., max_length=150)
    description: str = Field(..., max_length=500)
    display_icon: Optional[str] = Field(None, max_length=100)


class iotaServiceBase(CMSListNormalizerMixin):
    name: str = Field(..., min_length=1, max_length=255)
    summary: str = Field(..., min_length=1, max_length=500)
    description: str

    icon_identifier: Optional[str] = Field(None, max_length=100)

    features: List[ServiceFeatureSchema] = Field(default_factory=list)
    content_blocks: List[Dict[str, Any]] = Field(
        default_factory=list,
        description="Flexible layout elements for page builder rendering",
    )

    seo_metadata: SEOMetadataSchema = Field(default_factory=SEOMetadataSchema)

    is_active: bool = True
    sort_order: int = 0


class iotaServiceCreate(iotaServiceBase):
    slug: str = Field(..., min_length=1, max_length=255)
    cover_image_id: Optional[UUID] = None


class iotaServiceUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    summary: Optional[str] = Field(None, min_length=1, max_length=500)
    description: Optional[str] = None

    icon_identifier: Optional[str] = Field(None, max_length=100)

    features: Optional[List[ServiceFeatureSchema]] = None
    content_blocks: Optional[List[Dict[str, Any]]] = None
    seo_metadata: Optional[SEOMetadataSchema] = None

    is_active: Optional[bool] = None
    sort_order: Optional[int] = None
    cover_image_id: Optional[UUID] = None


class iotaServiceResponse(iotaServiceBase):
    id: UUID
    slug: str
    cover_image_id: Optional[UUID] = None
    cover_image: Optional[MediaAssetResponse] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# Backward-compatible aliases
companyServiceBase = iotaServiceBase
companyServiceCreate = iotaServiceCreate
companyServiceUpdate = iotaServiceUpdate
companyServiceResponse = iotaServiceResponse


# =====================================================================
# 2. ARTICLES / TECH BLOG SCHEMAS
# =====================================================================

class ArticleBase(CMSListNormalizerMixin):
    title: str = Field(..., min_length=1, max_length=255)
    summary: str = Field(..., min_length=1, max_length=500)
    category: str = Field("General", max_length=100)

    content_blocks: List[Dict[str, Any]] = Field(default_factory=list)
    seo_metadata: SEOMetadataSchema = Field(default_factory=SEOMetadataSchema)
    tags: List[str] = Field(default_factory=list)

    status: str = Field("published", description="draft, scheduled, published")
    is_published: bool = True
    published_at: Optional[datetime] = None


class ArticleCreate(ArticleBase):
    slug: str = Field(..., min_length=1, max_length=255)

    # Optional now: if frontend/script does not send it,
    # backend uses the logged-in user as author.
    author_id: Optional[UUID] = None

    cover_image_id: Optional[UUID] = None


class ArticleUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    summary: Optional[str] = Field(None, min_length=1, max_length=500)
    category: Optional[str] = Field(None, max_length=100)

    content_blocks: Optional[List[Dict[str, Any]]] = None
    seo_metadata: Optional[SEOMetadataSchema] = None
    tags: Optional[List[str]] = None

    status: Optional[str] = None
    is_published: Optional[bool] = None
    published_at: Optional[datetime] = None
    cover_image_id: Optional[UUID] = None


class ArticleResponse(ArticleBase):
    id: UUID
    slug: str
    author_id: UUID
    cover_image_id: Optional[UUID] = None
    cover_image: Optional[MediaAssetResponse] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# =====================================================================
# 3. DYNAMIC IOTA NEWS SCHEMAS
# =====================================================================

class NewsItemBase(CMSListNormalizerMixin):
    title: str = Field(..., min_length=1, max_length=255)
    summary: str = Field(..., min_length=1, max_length=500)

    content_blocks: List[Dict[str, Any]] = Field(default_factory=list)
    seo_metadata: SEOMetadataSchema = Field(default_factory=SEOMetadataSchema)

    is_breaking_news: bool = False
    is_published: bool = True

    # Optional now: backend will set it automatically when missing.
    published_at: Optional[datetime] = None


class NewsItemCreate(NewsItemBase):
    slug: str = Field(..., min_length=1, max_length=255)
    cover_image_id: Optional[UUID] = None


class NewsItemUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    summary: Optional[str] = Field(None, min_length=1, max_length=500)

    content_blocks: Optional[List[Dict[str, Any]]] = None
    seo_metadata: Optional[SEOMetadataSchema] = None

    is_breaking_news: Optional[bool] = None
    is_published: Optional[bool] = None
    published_at: Optional[datetime] = None
    cover_image_id: Optional[UUID] = None


class NewsItemResponse(NewsItemBase):
    id: UUID
    slug: str
    cover_image_id: Optional[UUID] = None
    cover_image: Optional[MediaAssetResponse] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True