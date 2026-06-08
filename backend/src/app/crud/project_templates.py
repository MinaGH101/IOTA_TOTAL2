from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.models.projects import ProjectTemplate, ProjectTemplateField
from app.schemas.projects import ProjectTemplateCreate, ProjectTemplateUpdate


async def get_template(db: AsyncSession, template_id: UUID):
    result = await db.execute(
        select(ProjectTemplate)
        .options(selectinload(ProjectTemplate.fields))
        .where(ProjectTemplate.id == template_id)
    )
    return result.scalar_one_or_none()


async def get_available_templates(db: AsyncSession, user_id: UUID):
    result = await db.execute(
        select(ProjectTemplate)
        .options(selectinload(ProjectTemplate.fields))
        .where(
            ProjectTemplate.is_active == True,
            (
                (ProjectTemplate.owner_id == user_id)
                | (ProjectTemplate.is_preset == True)
            )
        )
    )
    return result.scalars().all()


async def create_template(
    db: AsyncSession,
    owner_id: UUID,
    template_data: ProjectTemplateCreate,
    is_preset: bool = False,
):
    template = ProjectTemplate(
        owner_id=None if is_preset else owner_id,
        name=template_data.name,
        description=template_data.description,
        is_preset=is_preset,
    )

    db.add(template)
    await db.flush()

    for field_data in template_data.fields:
        field = ProjectTemplateField(
            template_id=template.id,
            **field_data.model_dump()
        )
        db.add(field)

    await db.commit()
    await db.refresh(template)
    return await get_template(db, template.id)


async def update_template(
    db: AsyncSession,
    template: ProjectTemplate,
    data: ProjectTemplateUpdate,
):
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(template, key, value)

    await db.commit()
    await db.refresh(template)
    return template


async def delete_template(db: AsyncSession, template: ProjectTemplate):
    await db.delete(template)
    await db.commit()
    return True