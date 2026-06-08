# src/app/models/crm.py
import uuid
from datetime import datetime, date
from typing import Optional, Dict, Any
from sqlalchemy import String, Text, Numeric, Date, DateTime, ForeignKey, Boolean
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base


class Lead(Base):
    """
    Tracks potential business opportunities, contact requests, 
    and prospective clients coming from the public website contact forms.
    """
    __tablename__ = "crm_leads"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), index=True, nullable=False)
    phone_number: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    iota_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    
    # Message context
    subject: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    message: Mapped[str] = mapped_column(Text, nullable=False)
    
    # Lead pipeline tracking
    status: Mapped[str] = mapped_column(String(50), default="new", index=True)  # e.g., 'new', 'contacted', 'qualified', 'lost'
    assigned_staff_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    assigned_staff = relationship("User", lazy="selectin")

    def __repr__(self) -> str:
        return f"<Lead from='{self.email}' status='{self.status}'>"


class ProjectInvoice(Base):
    """
    Handles financial billing tracking for specific ClientProject contracts.
    Powers the financial summaries and breakdown views in the client dashboard.
    """
    __tablename__ = "crm_invoices"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    invoice_number: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    
    project_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("client_projects.id", ondelete="RESTRICT"), index=True, nullable=False
    )
    
    amount: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    tax_amount: Mapped[float] = mapped_column(Numeric(12, 2), default=0.00)
    currency: Mapped[str] = mapped_column(String(10), default="USD")
    
    status: Mapped[str] = mapped_column(String(50), default="unpaid", index=True)  # e.g., 'unpaid', 'paid', 'overdue', 'cancelled'
    
    due_date: Mapped[date] = mapped_column(Date, nullable=False)
    paid_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    project = relationship("ClientProject", lazy="selectin")

    def __repr__(self) -> str:
        return f"<ProjectInvoice num='{self.invoice_number}' amount={self.amount} status='{self.status}'>"


class InteractionLog(Base):
    """
    Internal CRM notes tracking communication updates or timeline entries 
    made by iota employees regarding a specific client or project.
    """
    __tablename__ = "crm_interaction_logs"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # Interaction targets
    client_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    staff_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    project_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("client_projects.id", ondelete="SET NULL"), nullable=True
    )
    
    interaction_type: Mapped[str] = mapped_column(String(100))  # e.g., 'call', 'meeting', 'email', 'system_note'
    notes: Mapped[str] = mapped_column(Text, nullable=False)
    
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relationships
    client = relationship("User", foreign_keys=[client_id], lazy="selectin")
    staff = relationship("User", foreign_keys=[staff_id], lazy="selectin")
    project = relationship("ClientProject", lazy="selectin")

    def __repr__(self) -> str:
        return f"<InteractionLog type='{self.interaction_type}' client_id={self.client_id}>"