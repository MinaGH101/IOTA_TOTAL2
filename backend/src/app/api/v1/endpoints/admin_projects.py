# src/app/api/v1/endpoints/admin_projects.py
from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.v1.endpoints.admin_resources import require_admin_user
from app.core.database import get_db
from app.crud import projects as project_crud
from app.models.auth import User
from app.schemas import projects as project_schemas

router = APIRouter()


@router.get("/iota-projects", response_model=List[project_schemas.iotaProjectResponse])
async def list_iota_projects_admin(
    skip: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_user),
):
    """Admin endpoint: returns all iota portfolio projects, including unpublished drafts."""
    return await project_crud.iota_project.get_admin_list(db, skip=skip, limit=limit)


@router.post(
    "/iota-projects",
    response_model=project_schemas.iotaProjectResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_iota_project_admin(
    project_in: project_schemas.iotaProjectCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_user),
):
    """Creates a iota portfolio project from the documented API."""
    existing = await project_crud.iota_project.get_by_slug_admin(db, slug=project_in.slug)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A iota project with this slug already exists.",
        )
    return await project_crud.iota_project.create(db, obj_in=project_in)


@router.get("/iota-projects/{project_id}", response_model=project_schemas.iotaProjectResponse)
async def get_iota_project_admin(
    project_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_user),
):
    """Returns one iota project by ID, including drafts."""
    db_project = await project_crud.iota_project.get(db, id=project_id)
    if not db_project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="iota project not found.")
    return db_project


@router.put("/iota-projects/{project_id}", response_model=project_schemas.iotaProjectResponse)
async def update_iota_project_admin(
    project_id: UUID,
    project_update: project_schemas.iotaProjectUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_user),
):
    """Updates a iota portfolio project from the documented API."""
    db_project = await project_crud.iota_project.get(db, id=project_id)
    if not db_project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="iota project not found.")
    return await project_crud.iota_project.update(db, db_obj=db_project, obj_in=project_update)


@router.delete("/iota-projects/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_iota_project_admin(
    project_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin_user),
):
    """Deletes a iota portfolio project from the documented API."""
    db_project = await project_crud.iota_project.remove(db, id=project_id)
    if not db_project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="iota project not found.")
    return None
