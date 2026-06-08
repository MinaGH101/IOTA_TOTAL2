from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.v1.endpoints.auth import get_current_user
from app.core.database import get_db
from app.crud import projects as project_crud
from app.schemas import projects as project_schemas

router = APIRouter()


# =====================================================================
# 1. PUBLIC iota PORTFOLIO SHOWCASE ENDPOINTS
# =====================================================================
@router.get("/portfolio", response_model=List[project_schemas.iotaProjectResponse])
async def list_public_portfolio_projects(
    skip: int = 0,
    limit: int = 20,
    db: AsyncSession = Depends(get_db),
):
    """
    Public open-access collection list.

    Only published iota projects are returned here, so drafts created in the
    admin panel do not accidentally appear on the public website.
    """
    return await project_crud.iota_project.get_published(db, skip=skip, limit=limit)


@router.get("/portfolio/featured", response_model=List[project_schemas.iotaProjectResponse])
async def list_featured_portfolio_projects(db: AsyncSession = Depends(get_db)):
    """Fetches featured, published portfolio projects for the landing page."""
    return await project_crud.iota_project.get_featured(db, limit=6)


@router.get("/portfolio/{slug}", response_model=project_schemas.iotaProjectResponse)
async def get_public_portfolio_project_by_slug(slug: str, db: AsyncSession = Depends(get_db)):
    """Retrieves comprehensive public details for a portfolio page by slug."""
    db_project = await project_crud.iota_project.get_by_slug(db, slug=slug)
    if not db_project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The requested portfolio project record case study could not be located.",
        )
    return db_project


# =====================================================================
# 2. PRIVATE CUSTOMER WORKSPACE PORTAL ENDPOINTS
# =====================================================================
@router.get("/my-dashboard", response_model=List[project_schemas.ClientProjectResponse])
async def list_active_client_dashboard_projects(
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """Returns private client project dashboard records for the authenticated user."""
    if current_user.role == "client":
        return await project_crud.client_project.get_by_client(db, client_id=current_user.id)
    if current_user.role in ["admin", "employee"]:
        return await project_crud.client_project.get_by_employee(db, employee_id=current_user.id)
    return []


@router.get("/my-dashboard/action-required", response_model=List[project_schemas.ClientProjectResponse])
async def list_client_projects_awaiting_feedback(
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """Lists project entries where the client must provide feedback or take action."""
    if current_user.role != "client":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Action required tracking indicators are calculated exclusively for client relationship interfaces.",
        )
    return await project_crud.client_project.get_action_required_for_user(db, client_id=current_user.id)


@router.get("/my-dashboard/{slug}", response_model=project_schemas.ClientProjectResponse)
async def get_private_client_project_details_by_slug(
    slug: str,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """Returns a comprehensive overview of an ongoing client project engagement."""
    db_project = await project_crud.client_project.get_by_slug(db, slug=slug)
    if not db_project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The requested client workspace entry could not be discovered on this network pipeline.",
        )

    if current_user.role == "client" and db_project.client_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access Denied: You do not possess the digital certificate mapping token required to view this project record.",
        )

    return db_project
