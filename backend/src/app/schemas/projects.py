# src/app/schemas/projects.py
from pydantic import BaseModel, Field, field_validator
from uuid import UUID
from datetime import date, datetime
from typing import Optional, List, Dict, Any
from decimal import Decimal
from app.schemas.media import MediaAssetResponse
from enum import Enum

# =====================================================================
# 1. PUBLIC iota PROJECTS (PORTFOLIO CMS) SCHEMAS
# =====================================================================

class iotaProjectBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    description: str
    challenge: Optional[str] = None
    solution: Optional[str] = None
    results: Optional[str] = None
    location: Optional[str] = Field(None, max_length=255)
    completion_date: Optional[date] = None
    client_name: Optional[str] = Field(None, max_length=255)
    is_featured: bool = False
    is_published: bool = True
    content_blocks: List[Dict[str, Any]] = Field(default_factory=list)
    seo_metadata: Dict[str, Any] = Field(default_factory=dict)

    @field_validator("content_blocks", mode="before")
    @classmethod
    def normalize_content_blocks(cls, value):
        """
        Prevent response validation errors when older database rows contain
        NULL, {}, or {"blocks": [...]} instead of the expected list shape.
        """
        if value is None:
            return []

        if value == {}:
            return []

        if isinstance(value, dict):
            blocks = value.get("blocks")
            if isinstance(blocks, list):
                return blocks
            return []

        if isinstance(value, list):
            return value

        return []

class iotaProjectCreate(iotaProjectBase):
    slug: str = Field(..., min_length=1, max_length=255)
    cover_image_id: Optional[UUID] = None

class iotaProjectUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    challenge: Optional[str] = None
    solution: Optional[str] = None
    results: Optional[str] = None
    location: Optional[str] = Field(None, max_length=255)
    completion_date: Optional[date] = None
    client_name: Optional[str] = Field(None, max_length=255)
    is_featured: Optional[bool] = None
    is_published: Optional[bool] = None
    cover_image_id: Optional[UUID] = None
    content_blocks: Optional[List[Dict[str, Any]]] = None
    seo_metadata: Optional[Dict[str, Any]] = None

class iotaProjectResponse(iotaProjectBase):
    id: UUID
    slug: str
    cover_image_id: Optional[UUID] = None
    cover_image: Optional[MediaAssetResponse] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


#######################


class ProjectFieldTypeSchema(str, Enum):
    text = "text"
    long_text = "long_text"
    boolean = "boolean"
    integer = "integer"
    float = "float"
    date = "date"
    select = "select"
    multi_select = "multi_select"
    url = "url"
    email = "email"


class ProjectFieldFilledBySchema(str, Enum):
    iota = "iota"
    client = "client"
    both = "both"


class ProjectTemplateFieldBase(BaseModel):
    key: str = Field(..., min_length=1, max_length=100)
    label: str = Field(..., min_length=1, max_length=255)
    field_type: ProjectFieldTypeSchema

    required: bool = False
    filled_by: ProjectFieldFilledBySchema = ProjectFieldFilledBySchema.iota

    min_value: Optional[float] = None
    max_value: Optional[float] = None
    min_length: Optional[int] = None
    max_length: Optional[int] = None

    default_value: Optional[Dict[str, Any]] = None
    options: Optional[List[Dict[str, Any]]] = None

    help_text: Optional[str] = None
    placeholder: Optional[str] = None

    is_dashboard_filter: bool = False
    is_dashboard_metric: bool = False
    is_visible_to_client: bool = True

    sort_order: int = 0


class ProjectTemplateFieldCreate(ProjectTemplateFieldBase):
    pass


class ProjectTemplateFieldUpdate(BaseModel):
    label: Optional[str] = None
    field_type: Optional[ProjectFieldTypeSchema] = None
    required: Optional[bool] = None
    filled_by: Optional[ProjectFieldFilledBySchema] = None
    min_value: Optional[float] = None
    max_value: Optional[float] = None
    min_length: Optional[int] = None
    max_length: Optional[int] = None
    default_value: Optional[Dict[str, Any]] = None
    options: Optional[List[Dict[str, Any]]] = None
    help_text: Optional[str] = None
    placeholder: Optional[str] = None
    is_dashboard_filter: Optional[bool] = None
    is_dashboard_metric: Optional[bool] = None
    is_visible_to_client: Optional[bool] = None
    sort_order: Optional[int] = None


class ProjectTemplateFieldResponse(ProjectTemplateFieldBase):
    id: UUID

    class Config:
        from_attributes = True


class ProjectTemplateBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None


class ProjectTemplateCreate(ProjectTemplateBase):
    fields: List[ProjectTemplateFieldCreate] = Field(default_factory=list)


class ProjectTemplateUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None


class ProjectTemplateResponse(ProjectTemplateBase):
    id: UUID
    owner_id: Optional[UUID]
    is_preset: bool
    is_active: bool
    fields: List[ProjectTemplateFieldResponse] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ProjectFieldValueUpsert(BaseModel):
    field_id: UUID
    value: Dict[str, Any]




# =====================================================================
# 2. PRIVATE CLIENT PROJECTS (CRM OPERATIONAL HUB) SCHEMAS
# =====================================================================

class ProjectPhaseSchema(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    status: str = Field("pending", description="e.g., pending, in_progress, completed")
    due_date: Optional[date] = None
    completed_at: Optional[date] = None

class ClientProjectBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    start_date: date
    end_date: Optional[date] = None
    location: Optional[str] = Field(None, max_length=255)
    number_of_people_involved: int = Field(1, ge=1)
    total_budget: Decimal = Field(..., max_digits=12, decimal_places=2)
    amount_paid: Decimal = Field(Decimal("0.00"), max_digits=12, decimal_places=2)
    currency: str = Field("USD", max_length=10)
    current_state: str = Field("initiation", description="e.g., design, development, review")
    action_needed_by_user: bool = False
    action_description: Optional[str] = Field(None, max_length=500)
    phases: List[ProjectPhaseSchema] = Field(default_factory=list)

class ClientProjectCreate(ClientProjectBase):
    slug: str = Field(..., min_length=1, max_length=255)
    client_id: UUID
    employee_id: Optional[UUID] = None
    template_id: Optional[UUID] = None
    custom_fields: List[ProjectFieldValueUpsert] = Field(default_factory=list)

class ClientProjectUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    location: Optional[str] = Field(None, max_length=255)
    number_of_people_involved: Optional[int] = Field(None, ge=1)
    total_budget: Optional[Decimal] = Field(None, max_digits=12, decimal_places=2)
    amount_paid: Optional[Decimal] = Field(None, max_digits=12, decimal_places=2)
    currency: Optional[str] = Field(None, max_length=10)
    current_state: Optional[str] = None
    action_needed_by_user: Optional[bool] = None
    action_description: Optional[str] = Field(None, max_length=500)
    phases: Optional[List[ProjectPhaseSchema]] = None
    employee_id: Optional[UUID] = None

class ClientProjectResponse(ClientProjectBase):
    id: UUID
    slug: str
    client_id: UUID
    employee_id: Optional[UUID] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True




class ProjectWithTemplateResponse(ClientProjectResponse):
    template: Optional[ProjectTemplateResponse] = None
    custom_fields: List[Dict[str, Any]] = Field(default_factory=list)
# ---------------------------------------------------------------------
# Backward-compatible aliases.
# Some routers in this project use capitalized names while older schema
# classes were created with a lowercase `iota` prefix.
# ---------------------------------------------------------------------
iotaProjectBase = iotaProjectBase
iotaProjectCreate = iotaProjectCreate
iotaProjectUpdate = iotaProjectUpdate
iotaProjectResponse = iotaProjectResponse
