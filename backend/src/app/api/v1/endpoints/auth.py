# src/app/api/v1/endpoints/auth.py
from datetime import datetime, timedelta
import uuid

from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.database import get_db
from app.core import security
from app.crud import auth as auth_crud
from app.models.auth import Profile, Role, User
from app.schemas import auth as auth_schemas

router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


async def get_current_user(
    db: AsyncSession = Depends(get_db),
    token: str = Depends(oauth2_scheme),
) -> User:
    """
    Single source of truth for bearer-token authentication.

    Important: this function eager-loads profile, roles, and permissions so every
    admin/RBAC dependency sees the same user state.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(token, security.SECRET_KEY, algorithms=[security.ALGORITHM])
        user_id: str | None = payload.get("sub")
        token_type: str | None = payload.get("type")

        if user_id is None or token_type != "access":
            raise credentials_exception

        user_uuid = uuid.UUID(user_id)
    except (JWTError, ValueError):
        raise credentials_exception

    query = (
        select(User)
        .where(User.id == user_uuid)
        .options(
            selectinload(User.profile),
            selectinload(User.roles).selectinload(Role.permissions),
        )
    )
    result = await db.execute(query)
    user_record = result.scalar_one_or_none()

    if user_record is None:
        raise credentials_exception

    if not user_record.is_active:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Inactive user account")

    return user_record


@router.post("/register", response_model=auth_schemas.UserResponse, status_code=status.HTTP_201_CREATED)
async def register_user(user_in: auth_schemas.UserRegister, db: AsyncSession = Depends(get_db)):
    """Public registration endpoint."""
    existing_user = await auth_crud.user.get_by_email(db, email=user_in.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="An account with this email address already exists in our system.",
        )

    hashed_pass = security.get_password_hash(user_in.password)
    new_user = await auth_crud.user.register_new_user(db, obj_in=user_in, hashed_password=hashed_pass)
    return new_user


@router.post("/login", response_model=auth_schemas.Token)
async def login_access_token(
    request: Request,
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db),
):
    """
    OAuth2 compatible token login.

    Use username=<email> and password=<password> because OAuth2PasswordRequestForm
    names the email field `username`.
    """
    user_record = await auth_crud.user.get_by_email(db, email=form_data.username)
    if not user_record or not security.verify_password(form_data.password, user_record.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password configured.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not user_record.is_active:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Account is disabled.")

    access_token = security.create_access_token(subject=user_record.id)
    refresh_token = security.create_refresh_token(subject=user_record.id)

    token_hash = security.get_password_hash(refresh_token)
    session_expiry = datetime.utcnow() + timedelta(days=security.REFRESH_TOKEN_EXPIRE_DAYS)

    await auth_crud.session.create_session(
        db,
        user_id=user_record.id,
        token_hash=token_hash,
        ip=request.client.host if request.client else "unknown",
        agent=request.headers.get("user-agent", "unknown"),
        expires_at=session_expiry,
    )

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
    }




@router.get("/me", response_model=auth_schemas.UserMeResponse)
async def read_user_me(current_user: User = Depends(get_current_user)):
    return current_user


@router.patch("/me/profile", response_model=auth_schemas.UserMeResponse)
async def update_my_profile(
    payload: auth_schemas.ProfileUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    current_user_id = current_user.id
    current_user_email = current_user.email
    current_user_is_active = current_user.is_active

    current_user_roles = [
        {
            "id": role.id,
            "name": role.name,
            "slug": role.slug,
            "permissions": [
                {
                    "id": permission.id,
                    "name": permission.name,
                    "slug": permission.slug,
                }
                for permission in role.permissions
            ],
        }
        for role in current_user.roles
    ]

    result = await db.execute(
        select(Profile).where(Profile.user_id == current_user_id)
    )
    profile = result.scalar_one_or_none()

    update_data = payload.model_dump(exclude_unset=True)

    if profile is None:
        first_name = update_data.get("first_name")
        last_name = update_data.get("last_name")

        if not first_name or not last_name:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="first_name and last_name are required to create a profile.",
            )

        profile = Profile(
            user_id=current_user_id,
            first_name=first_name,
            last_name=last_name,
            phone_number=update_data.get("phone_number"),
            iota_name=update_data.get("iota_name"),
            address=update_data.get("address"),
        )
        db.add(profile)
    else:
        for key, value in update_data.items():
            setattr(profile, key, value)

    await db.commit()
    await db.refresh(profile)

    return {
        "id": current_user_id,
        "email": current_user_email,
        "is_active": current_user_is_active,
        "profile": {
            "id": profile.id,
            "user_id": profile.user_id,
            "first_name": profile.first_name,
            "last_name": profile.last_name,
            "phone_number": profile.phone_number,
            "iota_name": profile.iota_name,
            "address": profile.address,
            "created_at": profile.created_at,
            "updated_at": profile.updated_at,
        },
        "roles": current_user_roles,
    }


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout_session(
    token_payload: auth_schemas.Token,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Invalidates a refresh token session."""
    target_token_hash = security.get_password_hash(token_payload.refresh_token)
    active_session = await auth_crud.session.get_active_session(db, token_hash=target_token_hash)

    if active_session and active_session.user_id == current_user.id:
        await auth_crud.session.revoke_session(db, session_id=active_session.id)

    return None
