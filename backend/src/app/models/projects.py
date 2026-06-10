import enum
import uuid
from datetime import datetime, date
from typing import Optional

from sqlalchemy import (
    String,
    DateTime,
    Boolean,
    ForeignKey,
    Numeric,
    Date,
    JSON,
    Enum,
    Integer,
    Float,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class ProjectFieldType(str, enum.Enum):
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


class ProjectFieldFilledBy(str, enum.Enum):
    iota = "iota"
    client = "client"
    both = "both"


class iotaProject(Base):
    """
    Public marketing portfolio case studies.
    """
    __tablename__ = "iota_projects"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    description: Mapped[str] = mapped_column(String, nullable=False)

    content_blocks: Mapped[Optional[list]] = mapped_column(JSON, nullable=True)

    cover_image_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        ForeignKey("media_assets.id", ondelete="SET NULL"),
        nullable=True,
    )
    completion_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)

    is_featured: Mapped[bool] = mapped_column(Boolean, default=False)
    is_published: Mapped[bool] = mapped_column(Boolean, default=False)

    seo_title: Mapped[Optional[str]] = mapped_column(String(150), nullable=True)
    seo_description: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    cover_image = relationship("MediaAsset", foreign_keys=[cover_image_id], lazy="selectin")

    def __str__(self) -> str:
        return f"{self.title} ({self.slug})"


class ProjectFieldDefinition(Base):
    """
    Reusable field definitions.
    Example: pages_count, hosting_needed, budget_approved.
    """
    __tablename__ = "project_field_definitions"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    owner_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=True,
        index=True,
    )

    key: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    label: Mapped[str] = mapped_column(String(255), nullable=False)

    field_type: Mapped[ProjectFieldType] = mapped_column(
        Enum(ProjectFieldType),
        nullable=False,
    )

    required: Mapped[bool] = mapped_column(Boolean, default=False)

    filled_by: Mapped[ProjectFieldFilledBy] = mapped_column(
        Enum(ProjectFieldFilledBy),
        default=ProjectFieldFilledBy.iota,
        nullable=False,
    )

    min_value: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    max_value: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    min_length: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    max_length: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)

    default_value: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    options: Mapped[Optional[list]] = mapped_column(JSON, nullable=True)

    help_text: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    placeholder: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)

    is_dashboard_filter: Mapped[bool] = mapped_column(Boolean, default=False)
    is_dashboard_metric: Mapped[bool] = mapped_column(Boolean, default=False)
    is_visible_to_client: Mapped[bool] = mapped_column(Boolean, default=True)

    is_global: Mapped[bool] = mapped_column(Boolean, default=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    template_links = relationship(
        "ProjectTemplateField",
        back_populates="field",
        cascade="all, delete-orphan",
        overlaps="templates,field_definitions",
    )

    templates = relationship(
        "ProjectTemplate",
        secondary="project_template_fields",
        back_populates="field_definitions",
        overlaps="template_links,fields,template,field",
    )

    __table_args__ = (
        UniqueConstraint("owner_id", "key", name="uq_project_field_owner_key"),
    )

    def __str__(self) -> str:
        return f"{self.label} ({self.key})"


class ProjectTemplate(Base):
    """
    A project template made from multiple reusable field definitions.
    """
    __tablename__ = "project_templates"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    owner_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=True,
        index=True,
    )

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    is_preset: Mapped[bool] = mapped_column(Boolean, default=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    fields = relationship(
        "ProjectTemplateField",
        back_populates="template",
        cascade="all, delete-orphan",
        order_by="ProjectTemplateField.sort_order",
        overlaps="field_definitions,templates",
    )

    field_definitions = relationship(
        "ProjectFieldDefinition",
        secondary="project_template_fields",
        back_populates="templates",
        order_by="ProjectFieldDefinition.label",
        overlaps="fields,template,template_links,field",
    )

    projects = relationship("ClientProject", back_populates="template")

    def __str__(self) -> str:
        return self.name


class ProjectTemplateField(Base):
    """
    Internal link table between ProjectTemplate and ProjectFieldDefinition.
    This is NOT supposed to be manually managed in admin.
    """
    __tablename__ = "project_template_fields"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    template_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("project_templates.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    field_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("project_field_definitions.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    sort_order: Mapped[int] = mapped_column(Integer, default=0)

    required_override: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)

    filled_by_override: Mapped[Optional[ProjectFieldFilledBy]] = mapped_column(
        Enum(ProjectFieldFilledBy),
        nullable=True,
    )

    default_value_override: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)

    template = relationship(
        "ProjectTemplate",
        back_populates="fields",
        overlaps="field_definitions,templates",
    )

    field = relationship(
        "ProjectFieldDefinition",
        back_populates="template_links",
        overlaps="field_definitions,templates",
    )

    __table_args__ = (
        UniqueConstraint("template_id", "field_id", name="uq_template_field_definition"),
    )

    def __str__(self) -> str:
        template_name = self.template.name if self.template else str(self.template_id)
        field_name = self.field.label if self.field else str(self.field_id)
        field_key = self.field.key if self.field else ""
        return f"{template_name} → {field_name} ({field_key})"


class ClientProject(Base):
    """
    Private operational client projects managed inside the CRM dashboard.
    """
    __tablename__ = "client_projects"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)

    client_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )

    employee_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"),
        index=True,
        nullable=True,
    )

    template_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        ForeignKey("project_templates.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    start_date: Mapped[date] = mapped_column(Date, nullable=False)
    end_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)

    location: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    people_involved_count: Mapped[int] = mapped_column(Integer, default=1)

    phases: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)

    total_budget: Mapped[float] = mapped_column(Numeric(14, 2), default=0.0)
    amount_paid: Mapped[float] = mapped_column(Numeric(14, 2), default=0.0)

    current_state: Mapped[str] = mapped_column(String(50), default="planning")
    action_needed_by_user: Mapped[bool] = mapped_column(Boolean, default=False)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    client = relationship(
        "User",
        foreign_keys=[client_id],
        back_populates="client_projects",
    )

    assigned_employee = relationship(
        "User",
        foreign_keys=[employee_id],
        back_populates="managed_projects",
    )

    template = relationship("ProjectTemplate", back_populates="projects")

    field_values = relationship(
        "ProjectFieldValue",
        back_populates="project",
        cascade="all, delete-orphan",
    )

    message_threads = relationship(
        "MessageThread",
        back_populates="project",
        cascade="all, delete-orphan",
    )

    invoices = relationship(
        "ProjectInvoice",
        back_populates="project",
        cascade="all, delete-orphan",
    )

    def __str__(self) -> str:
        return f"{self.name} ({self.slug})"


class ProjectFieldValue(Base):
    """
    Internal value table.
    One row = one project's answer/value for one reusable field.
    This is NOT supposed to be manually managed in admin.
    """
    __tablename__ = "project_field_values"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    project_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("client_projects.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    field_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("project_field_definitions.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    value: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)

    filled_by_user_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    project = relationship("ClientProject", back_populates="field_values")
    field = relationship("ProjectFieldDefinition")

    __table_args__ = (
        UniqueConstraint("project_id", "field_id", name="uq_project_field_value"),
    )

    def __str__(self) -> str:
        project_name = self.project.name if self.project else str(self.project_id)
        field_name = self.field.label if self.field else str(self.field_id)
        field_key = self.field.key if self.field else ""
        return f"{project_name} → {field_name} ({field_key})"