from typing import Any, Dict, List, Optional
from uuid import UUID

from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.base import CRUDBase
from app.models.projects import ClientProject, iotaProject
from app.schemas.projects import (
    ClientProjectCreate,
    ClientProjectUpdate,
    iotaProjectCreate,
    iotaProjectUpdate,
)


class CRUDiotaProject(CRUDBase[iotaProject, iotaProjectCreate, iotaProjectUpdate]):
    """Database adapter for public portfolio/iota case-study records."""

    def _project_payload(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Keep only columns that really exist on iotaProject.

        The Pydantic schema currently contains frontend/CMS fields such as
        challenge, solution, results, client_name, location, and seo_metadata,
        while the SQLAlchemy model does not. Passing those directly into
        iotaProject(**data) raises a TypeError, so iota-project create
        and update must be explicit instead of using the generic CRUDBase create.
        """
        allowed = {
            "title",
            "slug",
            "description",
            "content_blocks",
            "cover_image_id",
            "completion_date",
            "is_featured",
            "is_published",
            "seo_title",
            "seo_description",
        }

        payload = {key: value for key, value in data.items() if key in allowed}

        seo_metadata = data.get("seo_metadata") or {}
        if isinstance(seo_metadata, dict):
            payload.setdefault("seo_title", seo_metadata.get("title"))
            payload.setdefault("seo_description", seo_metadata.get("description"))

        return payload

    async def create(self, db: AsyncSession, *, obj_in: iotaProjectCreate) -> iotaProject:
        data = obj_in.model_dump()
        db_obj = iotaProject(**self._project_payload(data))
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def update(
        self,
        db: AsyncSession,
        *,
        db_obj: iotaProject,
        obj_in: iotaProjectUpdate | Dict[str, Any],
    ) -> iotaProject:
        update_data = obj_in if isinstance(obj_in, dict) else obj_in.model_dump(exclude_unset=True)
        for field, value in self._project_payload(update_data).items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def get_by_slug(self, db: AsyncSession, *, slug: str) -> Optional[iotaProject]:
        """Retrieves a published portfolio project by its unique URL slug."""
        query = (
            select(iotaProject)
            .where(iotaProject.slug == slug, iotaProject.is_published.is_(True))
            .options(selectinload(iotaProject.cover_image))
        )
        result = await db.execute(query)
        return result.scalar_one_or_none()

    async def get_by_slug_admin(self, db: AsyncSession, *, slug: str) -> Optional[iotaProject]:
        """Retrieves a portfolio project by slug without public visibility filtering."""
        query = (
            select(iotaProject)
            .where(iotaProject.slug == slug)
            .options(selectinload(iotaProject.cover_image))
        )
        result = await db.execute(query)
        return result.scalar_one_or_none()

    async def get_published(
        self,
        db: AsyncSession,
        *,
        skip: int = 0,
        limit: int = 20,
    ) -> List[iotaProject]:
        """Fetches published iota projects for the public website portfolio page."""
        query = (
            select(iotaProject)
            .where(iotaProject.is_published.is_(True))
            .order_by(iotaProject.completion_date.desc().nullslast(), iotaProject.created_at.desc())
            .offset(skip)
            .limit(limit)
            .options(selectinload(iotaProject.cover_image))
        )
        result = await db.execute(query)
        return result.scalars().all()

    async def get_admin_list(
        self,
        db: AsyncSession,
        *,
        skip: int = 0,
        limit: int = 50,
    ) -> List[iotaProject]:
        """Fetches all iota projects for admin views, including drafts/unpublished records."""
        query = (
            select(iotaProject)
            .order_by(iotaProject.created_at.desc())
            .offset(skip)
            .limit(limit)
            .options(selectinload(iotaProject.cover_image))
        )
        result = await db.execute(query)
        return result.scalars().all()

    async def get_featured(self, db: AsyncSession, *, limit: int = 6) -> List[iotaProject]:
        """Fetches featured, published case studies for the landing page."""
        query = (
            select(iotaProject)
            .where(iotaProject.is_featured.is_(True), iotaProject.is_published.is_(True))
            .order_by(iotaProject.completion_date.desc().nullslast(), iotaProject.created_at.desc())
            .limit(limit)
            .options(selectinload(iotaProject.cover_image))
        )
        result = await db.execute(query)
        return result.scalars().all()


class CRUDClientProject(CRUDBase[ClientProject, ClientProjectCreate, ClientProjectUpdate]):
    """Database adapter for private operational enterprise project records."""

    async def get_by_slug(self, db: AsyncSession, *, slug: str) -> Optional[ClientProject]:
        """Retrieves a single operational contract by its unique lookup slug."""
        query = (
            select(ClientProject)
            .where(ClientProject.slug == slug)
            .options(selectinload(ClientProject.message_threads))
        )
        result = await db.execute(query)
        return result.scalar_one_or_none()

    async def get_by_client(self, db: AsyncSession, *, client_id: UUID) -> List[ClientProject]:
        """Retrieves all active project entities where the targeted user ID is the client."""
        query = (
            select(ClientProject)
            .where(ClientProject.client_id == client_id)
            .order_by(ClientProject.start_date.desc())
        )
        result = await db.execute(query)
        return result.scalars().all()

    async def get_by_employee(self, db: AsyncSession, *, employee_id: UUID) -> List[ClientProject]:
        """Retrieves all active projects assigned to a specific internal staff manager."""
        query = (
            select(ClientProject)
            .where(ClientProject.employee_id == employee_id)
            .order_by(ClientProject.start_date.desc())
        )
        result = await db.execute(query)
        return result.scalars().all()

    async def get_action_required_for_user(self, db: AsyncSession, *, client_id: UUID) -> List[ClientProject]:
        """Filters projects requiring feedback, signature, payment, or another client action."""
        query = (
            select(ClientProject)
            .where(ClientProject.client_id == client_id, ClientProject.action_needed_by_user.is_(True))
            .order_by(ClientProject.updated_at.desc())
        )
        result = await db.execute(query)
        return result.scalars().all()


iota_project = CRUDiotaProject(iotaProject)
client_project = CRUDClientProject(ClientProject)
