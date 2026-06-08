# src/app/core/seed.py

import os
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import get_password_hash
from app.models.auth import User, Role, UserRole, Profile


DEFAULT_ADMIN_EMAIL = os.getenv("DEFAULT_ADMIN_EMAIL", "admin@iota.com")
DEFAULT_ADMIN_PASSWORD = os.getenv("DEFAULT_ADMIN_PASSWORD", "123456")
DEFAULT_ADMIN_FIRST_NAME = os.getenv("DEFAULT_ADMIN_FIRST_NAME", "Admin")
DEFAULT_ADMIN_LAST_NAME = os.getenv("DEFAULT_ADMIN_LAST_NAME", "IOTA")
DEFAULT_ADMIN_IOTA_NAME = os.getenv("DEFAULT_ADMIN_IOTA_NAME", "IOTA")
LEGACY_ADMIN_EMAILS = [
    email.strip()
    for email in os.getenv("LEGACY_ADMIN_EMAILS", "admin@example.com").split(",")
    if email.strip()
]
RESET_DEFAULT_ADMIN_PASSWORD = (
    os.getenv("RESET_DEFAULT_ADMIN_PASSWORD", "false").lower() == "true"
)


async def seed_admin_user(db: AsyncSession) -> None:
    """
    Idempotently creates/updates the default admin user.

    Safe to run on every API startup.
    Does not use lazy relationship access, so it works correctly with AsyncSession.
    """

    # 1. Ensure admin role exists
    role_result = await db.execute(
        select(Role).where(Role.slug == "admin")
    )
    admin_role = role_result.scalar_one_or_none()

    if admin_role is None:
        admin_role = Role(
            name="Admin",
            slug="admin",
        )
        db.add(admin_role)
        await db.flush()

    # 2. Find admin user by new email first
    user_result = await db.execute(
        select(User).where(User.email == DEFAULT_ADMIN_EMAIL)
    )
    admin_user = user_result.scalar_one_or_none()

    # 3. If not found, try legacy emails
    if admin_user is None:
        for legacy_email in LEGACY_ADMIN_EMAILS:
            legacy_result = await db.execute(
                select(User).where(User.email == legacy_email)
            )
            admin_user = legacy_result.scalar_one_or_none()
            if admin_user is not None:
                admin_user.email = DEFAULT_ADMIN_EMAIL
                break

    # 4. Create admin user if missing
    if admin_user is None:
        admin_user = User(
            email=DEFAULT_ADMIN_EMAIL,
            hashed_password=get_password_hash(DEFAULT_ADMIN_PASSWORD),
            is_active=True,
        )
        db.add(admin_user)
        await db.flush()
    else:
        admin_user.is_active = True

        if RESET_DEFAULT_ADMIN_PASSWORD:
            admin_user.hashed_password = get_password_hash(DEFAULT_ADMIN_PASSWORD)

        await db.flush()

    # 5. Ensure profile exists WITHOUT lazy-loading admin_user.profile
    profile_result = await db.execute(
        select(Profile).where(Profile.user_id == admin_user.id)
    )
    profile = profile_result.scalar_one_or_none()

    if profile is None:
        profile = Profile(
            user_id=admin_user.id,
            first_name=DEFAULT_ADMIN_FIRST_NAME,
            last_name=DEFAULT_ADMIN_LAST_NAME,
            iota_name=DEFAULT_ADMIN_IOTA_NAME,
        )
        db.add(profile)
    else:
        profile.first_name = profile.first_name or DEFAULT_ADMIN_FIRST_NAME
        profile.last_name = profile.last_name or DEFAULT_ADMIN_LAST_NAME

        if hasattr(profile, "iota_name"):
            profile.iota_name = profile.iota_name or DEFAULT_ADMIN_IOTA_NAME

    await db.flush()

    # 6. Ensure admin role link exists
    link_result = await db.execute(
        select(UserRole).where(
            UserRole.user_id == admin_user.id,
            UserRole.role_id == admin_role.id,
        )
    )
    existing_link = link_result.scalar_one_or_none()

    if existing_link is None:
        db.add(
            UserRole(
                user_id=admin_user.id,
                role_id=admin_role.id,
            )
        )

    await db.commit()