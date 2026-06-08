# src/app/crud/auth.py
from typing import Optional, List
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload

from app.crud.base import CRUDBase
from app.models.auth import User, Profile, UserSession, Role
from app.schemas.auth import UserRegister, UserLogin

class CRUDUser(CRUDBase[User, UserRegister, UserLogin]):
    """
    Database interaction adapter for User and Profile accounts.
    Extends generic operations with strict security relational pipelines.
    """
    
    async def get_by_email(self, db: AsyncSession, *, email: str) -> Optional[User]:
        """
        Retrieves a user by their registered unique email address.
        Eagerly loads related profiles and permission roles to optimize auth tokens.
        """
        query = (
            select(User)
            .where(User.email == email)
            .options(
                selectinload(User.profile),
                selectinload(User.roles).selectinload(Role.permissions)
            )
        )
        result = await db.execute(query)
        return result.scalar_one_or_none()

    async def register_new_user(
        self, db: AsyncSession, *, obj_in: UserRegister, hashed_password: str
    ) -> User:
        """
        Transaction wrapper that guarantees atomic generation of user accounts.
        Ensures a profile data entry is generated and linked to the account record automatically.
        """
        # 1. Create central authentication credentials
        db_user = User(
            email=obj_in.email,
            hashed_password=hashed_password,
            is_active=True
        )
        db.add(db_user)
        await db.flush()  # Extract the primary key UUID without committing yet

        # 2. Build the corresponding linked metadata profile layer
        db_profile = Profile(
            user_id=db_user.id,
            first_name=obj_in.first_name,
            last_name=obj_in.last_name,
            phone_number=obj_in.phone_number,
            iota_name=obj_in.iota_name
        )
        db.add(db_profile)
        
        # 3. Commit both units securely as a single unit of work
        await db.commit()
        await db.refresh(db_user)
        return db_user


class CRUDUserSession:
    """
    Dedicated database engine utilities managing active tracking states,
    session verification records, and cryptographic refresh tokens.
    """
    
    async def create_session(
        self, db: AsyncSession, *, user_id: UUID, token_hash: str, ip: Optional[str], agent: Optional[str], expires_at
    ) -> UserSession:
        """Writes an active hardware device access row tracking entry into the system ledger."""
        db_session = UserSession(
            user_id=user_id,
            refresh_token_hash=token_hash,
            ip_address=ip,
            user_agent=agent,
            expires_at=expires_at
        )
        db.add(db_session)
        await db.commit()
        await db.refresh(db_session)
        return db_session

    async def get_active_session(self, db: AsyncSession, *, token_hash: str) -> Optional[UserSession]:
        """Retrieves a specific refresh token session entry only if it hasn't been explicitly revoked."""
        query = select(UserSession).where(
            UserSession.refresh_token_hash == token_hash,
            UserSession.revoked_at == None
        )
        result = await db.execute(query)
        return result.scalar_one_or_none()

    async def revoke_session(self, db: AsyncSession, *, session_id: UUID) -> Optional[UserSession]:
        """Applies a revocation timestamp to log out an individual device session path cleanly."""
        query = select(UserSession).where(UserSession.id == session_id)
        result = await db.execute(query)
        db_session = result.scalar_one_or_none()
        
        if db_session:
            db_session.revoked_at = db_session.created_at.utcnow()
            db.add(db_session)
            await db.commit()
            await db.refresh(db_session)
        return db_session


# Instantiated singletons for export throughout the layer
user = CRUDUser(User)
session = CRUDUserSession()