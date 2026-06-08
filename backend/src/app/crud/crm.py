# src/app/crud/crm.py
from typing import List, Optional, Any
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import and_

from app.crud.base import CRUDBase
from app.models.crm import Lead, ProjectInvoice, InteractionLog
from app.schemas.crm import LeadCreate, ProjectInvoiceCreate, InteractionLogCreate


class CRUDLead(CRUDBase[Lead, LeadCreate, Any]):
    """
    Database driver managing marketing leads and site contact form entries.
    """

    async def get_by_status(self, db: AsyncSession, *, status: str, skip: int = 0, limit: int = 50) -> List[Lead]:
        """Filters contact form entries based on their current pipeline step (e.g., 'new', 'contacted')."""
        query = (
            select(Lead)
            .where(Lead.status == status)
            .order_by(Lead.created_at.desc())
            .offset(skip)
            .limit(limit)
        )
        result = await db.execute(query)
        return result.scalars().all()

    async def assign_lead(self, db: AsyncSession, *, lead_id: UUID, staff_id: UUID) -> Optional[Lead]:
        """Assigns responsibility of a raw incoming lead to an internal staff member account."""
        db_lead = await self.get(db, id=lead_id)
        if db_lead:
            db_lead.assigned_staff_id = staff_id
            db_lead.status = "contacted"
            db.add(db_lead)
            await db.commit()
            await db.refresh(db_lead)
        return db_lead


class CRUDProjectInvoice(CRUDBase[ProjectInvoice, ProjectInvoiceCreate, Any]):
    """
    Database driver processing billing agreements, financial tracking, and invoices.
    """

    async def get_by_project(self, db: AsyncSession, *, project_id: UUID) -> List[ProjectInvoice]:
        """Retrieves every commercial invoice record issued against a project tracking code."""
        query = (
            select(ProjectInvoice)
            .where(ProjectInvoice.project_id == project_id)
            .order_by(ProjectInvoice.due_date.asc())
        )
        result = await db.execute(query)
        return result.scalars().all()

    async def get_overdue_invoices(self, db: AsyncSession) -> List[ProjectInvoice]:
        """Queries the data engine ledger for items that have breached their due date without clearance flags."""
        from datetime import date
        query = (
            select(ProjectInvoice)
            .where(and_(ProjectInvoice.status == "unpaid", ProjectInvoice.due_date < date.today()))
            .order_by(ProjectInvoice.due_date.asc())
        )
        result = await db.execute(query)
        return result.scalars().all()


class CRUDInteractionLog(CRUDBase[InteractionLog, InteractionLogCreate, Any]):
    """
    Database driver archiving corporate staff communication histories and activity updates.
    """

    async def get_client_history(self, db: AsyncSession, *, client_id: UUID) -> List[InteractionLog]:
        """Compiles a historical activity timeline summary of notes left regarding a client."""
        query = (
            select(InteractionLog)
            .where(InteractionLog.client_id == client_id)
            .order_by(InteractionLog.created_at.desc())
            .options(selectinload(InteractionLog.staff))
        )
        result = await db.execute(query)
        return result.scalars().all()


# Instantiated singletons for export throughout the layer
lead = CRUDLead(Lead)
project_invoice = CRUDProjectInvoice(ProjectInvoice)
interaction_log = CRUDInteractionLog(InteractionLog)