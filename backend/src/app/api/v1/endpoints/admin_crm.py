# src/app/api/v1/endpoints/admin_crm.py
from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.api.v1.endpoints.admin_resources import require_admin_user
from app.core.database import get_db
from app.models.auth import Role, User
from app.schemas.auth import UserMeResponse

router = APIRouter()


@router.get("/users", response_model=List[UserMeResponse])
async def admin_get_all_users(
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(require_admin_user),
):
    """Admin only: fetch all registered users with profiles, roles, and permissions."""
    query = select(User).options(
        selectinload(User.profile),
        selectinload(User.roles).selectinload(Role.permissions),
    )
    result = await db.execute(query)
    return result.scalars().all()
