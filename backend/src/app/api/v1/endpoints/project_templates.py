from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.auth import User
from app.api.v1.endpoints.auth import get_current_user
from app.schemas.projects import (
    ProjectTemplateCreate,
    ProjectTemplateUpdate,
    ProjectTemplateResponse,
)
from app.crud.project_templates import (
    get_template,
    get_available_templates,
    create_template,
    update_template,
    delete_template,
)

router = APIRouter()


def is_admin(user: User) -> bool:
    return any(role.name == "admin" or role.slug == "admin" for role in user.roles)


@router.get("/", response_model=list[ProjectTemplateResponse])
async def list_project_templates(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await get_available_templates(db, current_user.id)


@router.post("/", response_model=ProjectTemplateResponse, status_code=status.HTTP_201_CREATED)
async def create_project_template(
    data: ProjectTemplateCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await create_template(db, current_user.id, data, is_preset=False)


@router.post("/presets", response_model=ProjectTemplateResponse, status_code=status.HTTP_201_CREATED)
async def create_project_template_preset(
    data: ProjectTemplateCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if not is_admin(current_user):
        raise HTTPException(status_code=403, detail="Only admins can create preset templates")

    return await create_template(db, current_user.id, data, is_preset=True)


@router.get("/{template_id}", response_model=ProjectTemplateResponse)
async def get_project_template(
    template_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    template = await get_template(db, template_id)

    if not template:
        raise HTTPException(status_code=404, detail="Template not found")

    if not template.is_preset and template.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed")

    return template


@router.patch("/{template_id}", response_model=ProjectTemplateResponse)
async def update_project_template(
    template_id: UUID,
    data: ProjectTemplateUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    template = await get_template(db, template_id)

    if not template:
        raise HTTPException(status_code=404, detail="Template not found")

    if template.is_preset:
        if not is_admin(current_user):
            raise HTTPException(status_code=403, detail="Only admins can edit presets")
    elif template.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed")

    return await update_template(db, template, data)


@router.delete("/{template_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_project_template(
    template_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    template = await get_template(db, template_id)

    if not template:
        raise HTTPException(status_code=404, detail="Template not found")

    if template.is_preset:
        if not is_admin(current_user):
            raise HTTPException(status_code=403, detail="Only admins can delete presets")
    elif template.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed")

    await delete_template(db, template)
    return None