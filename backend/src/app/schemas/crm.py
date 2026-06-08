# src/app/schemas/crm.py
from pydantic import BaseModel, Field, EmailStr
from uuid import UUID
from datetime import date, datetime
from typing import Optional
from decimal import Decimal

# =====================================================================
# 1. CRM LEADS SCHEMAS (CONTACT / SUBMISSION FORMS)
# =====================================================================

class LeadBase(BaseModel):
    full_name: str = Field(..., min_length=1, max_length=255)
    email: EmailStr
    phone_number: Optional[str] = Field(None, max_length=50)
    iota_name: Optional[str] = Field(None, max_length=255)
    subject: Optional[str] = Field(None, max_length=255)
    message: str = Field(..., min_length=1)

class LeadCreate(LeadBase):
    pass

class LeadStatusUpdate(BaseModel):
    status: str = Field(..., description="e.g., new, contacted, qualified, lost")
    assigned_staff_id: Optional[UUID] = None

class LeadResponse(LeadBase):
    id: UUID
    status: str
    assigned_staff_id: Optional[UUID] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# =====================================================================
# 2. INVOICING & TRANSACTION SUMMARIES SCHEMAS
# =====================================================================

class ProjectInvoiceBase(BaseModel):
    invoice_number: str = Field(..., min_length=1, max_length=100)
    amount: Decimal = Field(..., max_digits=12, decimal_places=2, ge=0.00)
    tax_amount: Decimal = Field(Decimal("0.00"), max_digits=12, decimal_places=2, ge=0.00)
    currency: str = Field("USD", max_length=10)
    status: str = Field("unpaid", description="e.g., unpaid, paid, overdue, cancelled")
    due_date: date

class ProjectInvoiceCreate(ProjectInvoiceBase):
    project_id: UUID

class ProjectInvoiceUpdate(BaseModel):
    status: Optional[str] = None
    amount: Optional[Decimal] = Field(None, max_digits=12, decimal_places=2, ge=0.00)
    tax_amount: Optional[Decimal] = Field(None, max_digits=12, decimal_places=2, ge=0.00)
    due_date: Optional[date] = None
    paid_at: Optional[datetime] = None

class ProjectInvoiceResponse(ProjectInvoiceBase):
    id: UUID
    project_id: UUID
    paid_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# =====================================================================
# 3. CRM INTERACTION LOG NOTES SCHEMAS
# =====================================================================

class InteractionLogBase(BaseModel):
    interaction_type: str = Field(..., description="e.g., call, meeting, email, system_note")
    notes: str = Field(..., min_length=1)
    project_id: Optional[UUID] = None

class InteractionLogCreate(InteractionLogBase):
    client_id: UUID
    staff_id: UUID

class InteractionLogResponse(InteractionLogBase):
    id: UUID
    client_id: UUID
    staff_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True