# src/app/api/v1/endpoints/admin_crm.py
from typing import List, Optional
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

# Core dependencies mapping paths
from app.core.database import get_db
from app.api.v1.endpoints.auth import get_current_user
from app.crud import crm as crm_crud
from app.crud import projects as project_crud
from app.schemas import crm as crm_schemas
from app.schemas import projects as project_schemas

router = APIRouter()


def check_administrative_privileges(current_user):
    """
    Internal guard validating that the active session holder possesses 
    administrative or staff privileges before allowing modification of operational fields.
    """
    if current_user.role not in ["admin", "employee"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access Denied: You do not possess the required corporate permissions to execute this operational task."
        )


# =====================================================================
# 1. ADMIN LEADS ENDPOINTS
# =====================================================================

@router.get("/leads", response_model=List[crm_schemas.LeadResponse])
async def list_leads(
    status_filter: Optional[str] = None,
    skip: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """
    Compiles a comprehensive timeline ledger of public submission contact entries.
    Protected strictly for admin or staff operations.
    """
    check_administrative_privileges(current_user)
    
    if status_filter:
        return await crm_crud.lead.get_by_status(db, status=status_filter, skip=skip, limit=limit)
    return await crm_crud.lead.get_multi(db, skip=skip, limit=limit)


@router.put("/leads/{lead_id}/assign", response_model=crm_schemas.LeadResponse)
async def assign_incoming_lead(
    lead_id: UUID,
    staff_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """ Binds an internal employee ID to a prospective opportunity record. """
    check_administrative_privileges(current_user)
    
    updated_lead = await crm_crud.lead.assign_lead(db, lead_id=lead_id, staff_id=staff_id)
    if not updated_lead:
        raise HTTPException(status_code=404, detail="The targeted pipeline lead record entry could not be found.")
    return updated_lead


# =====================================================================
# 2. ADMIN OPERATIONAL PROJECT DASHBOARD ENDPOINTS
# =====================================================================

@router.post("/projects", response_model=project_schemas.ClientProjectResponse, status_code=status.HTTP_201_CREATED)
async def provision_client_project(
    project_in: project_schemas.ClientProjectCreate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """ Registers a fresh commercial workspace instance assigned to a designated target client account. """
    check_administrative_privileges(current_user)
    return await project_crud.client_project.create(db, obj_in=project_in)


@router.put("/projects/{project_id}", response_model=project_schemas.ClientProjectResponse)
async def modify_project_pipeline(
    project_id: UUID,
    project_update: project_schemas.ClientProjectUpdate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """
    Modifies financial parameters, flags required customer actions, or re-orders milestone configurations.
    Updates propagate dynamically to the client's profile hub interface on save.
    """
    check_administrative_privileges(current_user)
    
    db_project = await project_crud.client_project.get(db, id=project_id)
    if not db_project:
        raise HTTPException(status_code=404, detail="Operational contract index entry not found.")
        
    return await project_crud.client_project.update(db, db_obj=db_project, obj_in=project_update)


# =====================================================================
# 3. ADMIN FINANCIAL INVOICING ENDPOINTS
# =====================================================================

@router.post("/invoices", response_model=crm_schemas.ProjectInvoiceResponse, status_code=status.HTTP_201_CREATED)
async def issue_commercial_invoice(
    invoice_in: crm_schemas.ProjectInvoiceCreate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """ Dispatches a financial invoice transaction row item against an operational client contract id. """
    check_administrative_privileges(current_user)
    return await crm_crud.project_invoice.create(db, obj_in=invoice_in)


@router.put("/invoices/{invoice_id}", response_model=crm_schemas.ProjectInvoiceResponse)
async def reconcile_invoice_status(
    invoice_id: UUID,
    invoice_update: crm_schemas.ProjectInvoiceUpdate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """ Updates ledger item validation parameters, clearance tags, and processing timestamps. """
    check_administrative_privileges(current_user)
    
    db_invoice = await crm_crud.project_invoice.get(db, id=invoice_id)
    if not db_invoice:
        raise HTTPException(status_code=404, detail="Target commercial invoice record row not found.")
        
    return await crm_crud.project_invoice.update(db, db_obj=db_invoice, obj_in=invoice_update)


# =====================================================================
# 4. ADMIN INTERACTION TIMELINE ENDPOINTS
# =====================================================================

@router.post("/interactions", response_model=crm_schemas.InteractionLogResponse, status_code=status.HTTP_201_CREATED)
async def append_crm_interaction_note(
    log_in: crm_schemas.InteractionLogCreate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """ Logs a custom employee communication update, timeline update, or manual internal note entry. """
    check_administrative_privileges(current_user)
    return await crm_crud.interaction_log.create(db, obj_in=log_in)


@router.get("/clients/{client_id}/history", response_model=List[crm_schemas.InteractionLogResponse])
async def view_client_interaction_timeline(
    client_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """ Compiles the chronological ledger timeline notes left regarding a target client's account profile code. """
    check_administrative_privileges(current_user)
    return await crm_crud.interaction_log.get_client_history(db, client_id=client_id)