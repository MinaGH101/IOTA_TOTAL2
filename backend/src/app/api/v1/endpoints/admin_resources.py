from __future__ import annotations

import enum
import uuid
from datetime import date, datetime
from decimal import Decimal
from typing import Any, Dict, Optional, Type

from fastapi import APIRouter, Depends, HTTPException, Query, Request, status
from sqlalchemy import String, Text, delete, func, inspect, or_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import DeclarativeBase

from app.api.v1.endpoints.auth import get_current_user
from app.core.database import get_db
from app.models.auth import (
    Permission,
    Profile,
    Role,
    RolePermission,
    User,
    UserRole,
    UserSession,
)
from app.models.cms import Article, NewsItem, iotaService
from app.models.communication import (
    Message,
    MessageThread,
    Notification,
    ThreadParticipant,
)
from app.models.crm import InteractionLog, Lead, ProjectInvoice
from app.models.media import MediaAsset
from app.models.projects import (
    ClientProject,
    iotaProject,
    ProjectFieldDefinition,
    ProjectFieldValue,
    ProjectTemplate,
    ProjectTemplateField,
)

router = APIRouter()

ModelType = Type[DeclarativeBase]


# Every SQLAdmin ModelView in main.py is represented here, plus bridge tables
# needed by React for assigning roles, permissions, and thread participants.
ADMIN_MODELS: Dict[str, ModelType] = {
    "users": User,
    "profiles": Profile,
    "roles": Role,
    "permissions": Permission,
    "user-sessions": UserSession,
    "user-roles": UserRole,
    "role-permissions": RolePermission,
    "media-assets": MediaAsset,
    "iota-projects": iotaProject,
    "client-projects": ClientProject,
    "iota-services": iotaService,
    "articles": Article,
    "news-items": NewsItem,
    "message-threads": MessageThread,
    "messages": Message,
    "thread-participants": ThreadParticipant,
    "notifications": Notification,
    "leads": Lead,
    "project-invoices": ProjectInvoice,
    "interaction-logs": InteractionLog,
    "project-templates": ProjectTemplate,
    "project-field-definitions": ProjectFieldDefinition,
    "project-template-fields": ProjectTemplateField,
    "project-field-values": ProjectFieldValue,
}

SENSITIVE_OUTPUT_FIELDS = {"hashed_password", "refresh_token_hash"}
PROTECTED_WRITE_FIELDS = {"id", "created_at", "updated_at", "revoked_at"}

RESOURCE_LABEL_FIELDS: Dict[str, tuple[str, ...]] = {
    "users": ("email",),
    "profiles": ("first_name", "last_name", "iota_name"),
    "roles": ("name", "slug"),
    "permissions": ("name", "slug"),
    "media-assets": ("original_name", "file_name", "alt_text"),
    "iota-projects": ("title", "slug"),
    "client-projects": ("name", "slug"),
    "iota-services": ("name", "slug"),
    "articles": ("title", "slug"),
    "news-items": ("title", "slug"),
    "project-templates": ("name",),
    "project-field-definitions": ("label", "key"),
}


def _role_names(user: User) -> set[str]:
    """
    Return normalized role names/slugs for the current user.

    This supports both:
    - many-to-many roles: user.roles -> Role(name="Admin", slug="admin")
    - legacy direct role string: user.role
    """
    names: set[str] = set()

    for role in getattr(user, "roles", []) or []:
        for attr in ("name", "slug"):
            value = getattr(role, attr, None)
            if value:
                names.add(str(value).strip().lower())

    direct_role = getattr(user, "role", None)
    if direct_role:
        names.add(str(direct_role).strip().lower())

    return names


def require_admin_user(current_user: User = Depends(get_current_user)) -> User:
    """
    Shared admin dependency.

    Use this in every admin endpoint instead of checking emails like
    admin@example.com. It checks role name and slug case-insensitively.
    """
    allowed = {"admin", "superadmin", "super_admin", "staff", "employee", "manager"}

    if _role_names(current_user).isdisjoint(allowed):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Administrative privileges required.",
        )

    return current_user


def _get_model(resource: str) -> ModelType:
    model = ADMIN_MODELS.get(resource)
    if not model:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unknown admin resource '{resource}'. Use GET /api/v1/admin/resources to see valid resources.",
        )
    return model


def _columns(model: ModelType):
    return list(inspect(model).columns)


def _column_map(model: ModelType) -> Dict[str, Any]:
    return {column.key: column for column in _columns(model)}


def _primary_key_column(model: ModelType):
    pk = inspect(model).primary_key
    if not pk:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Resource {model.__name__} has no primary key.",
        )
    return pk[0]


def _python_type(column: Any) -> Optional[type]:
    try:
        return column.type.python_type
    except Exception:
        return None


def _coerce_value(column: Any, value: Any) -> Any:
    if value is None:
        return None

    python_type = _python_type(column)

    if python_type is uuid.UUID or column.type.__class__.__name__.lower().endswith("uuid"):
        if isinstance(value, uuid.UUID):
            return value
        return uuid.UUID(str(value))

    if isinstance(python_type, type) and issubclass(python_type, enum.Enum):
        if isinstance(value, python_type):
            return value
        return python_type(value)

    if python_type is datetime:
        if isinstance(value, datetime):
            return value
        return datetime.fromisoformat(str(value).replace("Z", "+00:00"))

    if python_type is date:
        if isinstance(value, date) and not isinstance(value, datetime):
            return value
        return date.fromisoformat(str(value))

    if python_type is Decimal:
        return Decimal(str(value))

    if python_type in {int, float, str, bool}:
        if python_type is bool and isinstance(value, str):
            return value.lower() in {"1", "true", "yes", "on"}
        return python_type(value)

    return value


def _serialize_value(value: Any) -> Any:
    if isinstance(value, uuid.UUID):
        return str(value)

    if isinstance(value, datetime):
        return value.isoformat()

    if isinstance(value, date):
        return value.isoformat()

    if isinstance(value, Decimal):
        return float(value)

    if isinstance(value, enum.Enum):
        return value.value

    return value


def _display_label_for_obj(obj: Any, resource: Optional[str] = None) -> str:
    """Return a human-readable label for admin dropdowns/lists."""
    model_name = type(obj).__name__

    if resource is None:
        for key, model in ADMIN_MODELS.items():
            if model is type(obj):
                resource = key
                break

    fields = RESOURCE_LABEL_FIELDS.get(resource or "", ())
    values = []

    for field in fields:
        value = getattr(obj, field, None)
        if value:
            values.append(str(value))

    if values:
        return " - ".join(values)

    for fallback in ("name", "title", "email", "slug", "original_name", "file_name"):
        value = getattr(obj, fallback, None)
        if value:
            return str(value)

    obj_id = getattr(obj, "id", None)
    return str(obj_id) if obj_id is not None else model_name



def _serialize_model(obj: Any) -> Dict[str, Any]:
    data: Dict[str, Any] = {}

    for column in _columns(type(obj)):
        if column.key in SENSITIVE_OUTPUT_FIELDS:
            continue
        data[column.key] = _serialize_value(getattr(obj, column.key))

    data["display_label"] = _display_label_for_obj(obj)

    return data


def _payload_for_model(model: ModelType, payload: Dict[str, Any], *, partial: bool) -> Dict[str, Any]:
    columns = _column_map(model)
    clean: Dict[str, Any] = {}

    for key, value in payload.items():
        if key not in columns:
            continue

        if key in PROTECTED_WRITE_FIELDS:
            continue

        column = columns[key]

        if not partial and column.primary_key:
            continue

        clean[key] = _coerce_value(column, value)

    return clean


async def _get_or_404(db: AsyncSession, model: ModelType, item_id: str) -> Any:
    pk = _primary_key_column(model)

    try:
        typed_id = _coerce_value(pk, item_id)
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Invalid item id.",
        )

    result = await db.execute(select(model).where(pk == typed_id))
    obj = result.scalar_one_or_none()

    if obj is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found.",
        )

    return obj


@router.get("/resources")
async def list_admin_resources(
    _: User = Depends(require_admin_user),
) -> Dict[str, Any]:
    """
    List every admin-panel database resource exposed to Swagger/OpenAPI.
    """
    return {
        "resources": [
            {
                "key": key,
                "model": model.__name__,
                "list_url": f"/api/v1/admin/resources/{key}",
                "schema_url": f"/api/v1/admin/resources/{key}/schema",
            }
            for key, model in ADMIN_MODELS.items()
        ]
    }


@router.get("/resources/{resource}/schema")
async def get_resource_schema(
    resource: str,
    _: User = Depends(require_admin_user),
) -> Dict[str, Any]:
    """
    Return column metadata so the React admin UI can build forms dynamically.
    """
    model = _get_model(resource)
    columns = []

    for column in _columns(model):
        columns.append(
            {
                "name": column.key,
                "type": column.type.__class__.__name__,
                "nullable": column.nullable,
                "primary_key": column.primary_key,
                "unique": bool(getattr(column, "unique", False)),
                "indexed": bool(getattr(column, "index", False)),
                "default": column.default is not None or column.server_default is not None,
                "read_only": column.key in PROTECTED_WRITE_FIELDS or column.primary_key,
                "sensitive": column.key in SENSITIVE_OUTPUT_FIELDS,
            }
        )

    return {
        "resource": resource,
        "model": model.__name__,
        "display_fields": list(RESOURCE_LABEL_FIELDS.get(resource, ())),
        "columns": columns,
    }


@router.get("/resources/{resource}")
async def list_resource_items(
    resource: str,
    request: Request,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    search: Optional[str] = Query(None),
    order_by: Optional[str] = Query(None),
    order_dir: str = Query("desc", pattern="^(asc|desc)$"),
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_admin_user),
) -> Dict[str, Any]:
    """
    List records for any admin-panel resource with pagination, search, filtering, and sorting.
    """
    model = _get_model(resource)
    columns = _column_map(model)

    stmt = select(model)
    count_stmt = select(func.count()).select_from(model)
    conditions = []

    reserved = {"skip", "limit", "search", "order_by", "order_dir"}

    for key, value in request.query_params.items():
        if key in reserved or key not in columns:
            continue
        conditions.append(getattr(model, key) == _coerce_value(columns[key], value))

    if search:
        searchable = [
            getattr(model, column.key).ilike(f"%{search}%")
            for column in _columns(model)
            if isinstance(column.type, (String, Text))
        ]
        if searchable:
            conditions.append(or_(*searchable))

    for condition in conditions:
        stmt = stmt.where(condition)
        count_stmt = count_stmt.where(condition)

    if order_by and order_by in columns:
        order_column = getattr(model, order_by)
    else:
        order_column = getattr(model, "created_at", getattr(model, _primary_key_column(model).key))

    stmt = stmt.order_by(order_column.asc() if order_dir == "asc" else order_column.desc())
    stmt = stmt.offset(skip).limit(limit)

    total = (await db.execute(count_stmt)).scalar_one()
    result = await db.execute(stmt)
    items = [_serialize_model(obj) for obj in result.scalars().all()]

    return {
        "resource": resource,
        "skip": skip,
        "limit": limit,
        "total": total,
        "items": items,
    }


@router.post("/resources/{resource}", status_code=status.HTTP_201_CREATED)
async def create_resource_item(
    resource: str,
    payload: Dict[str, Any],
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_admin_user),
) -> Dict[str, Any]:
    """
    Create a record for any admin-panel resource.
    """
    model = _get_model(resource)
    data = _payload_for_model(model, payload, partial=False)
    obj = model(**data)
    db.add(obj)

    try:
        await db.commit()
    except IntegrityError as exc:
        await db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc.orig))

    await db.refresh(obj)
    return _serialize_model(obj)


@router.get("/resources/{resource}/{item_id}")
async def get_resource_item(
    resource: str,
    item_id: str,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_admin_user),
) -> Dict[str, Any]:
    """
    Get one record from any admin-panel resource.
    """
    model = _get_model(resource)
    obj = await _get_or_404(db, model, item_id)
    return _serialize_model(obj)


@router.patch("/resources/{resource}/{item_id}")
async def update_resource_item(
    resource: str,
    item_id: str,
    payload: Dict[str, Any],
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_admin_user),
) -> Dict[str, Any]:
    """
    Partially update a record for any admin-panel resource.
    """
    model = _get_model(resource)
    obj = await _get_or_404(db, model, item_id)
    data = _payload_for_model(model, payload, partial=True)

    for key, value in data.items():
        setattr(obj, key, value)

    try:
        await db.commit()
    except IntegrityError as exc:
        await db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc.orig))

    await db.refresh(obj)
    return _serialize_model(obj)


@router.delete("/resources/{resource}/{item_id}", status_code=status.HTTP_200_OK)
async def delete_resource_item(
    resource: str,
    item_id: str,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_admin_user),
) -> Dict[str, Any]:
    """
    Delete one record from any admin-panel resource.
    """
    model = _get_model(resource)
    obj = await _get_or_404(db, model, item_id)
    await db.delete(obj)
    await db.commit()
    return {"detail": "Resource item deleted successfully."}


@router.post("/rbac/users/{user_id}/roles/{role_id}", status_code=status.HTTP_201_CREATED)
async def assign_role_to_user(
    user_id: uuid.UUID,
    role_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_admin_user),
) -> Dict[str, Any]:
    """
    Assign a role to a user for React admin role-management screens.
    """
    existing = await db.execute(
        select(UserRole).where(
            UserRole.user_id == user_id,
            UserRole.role_id == role_id,
        )
    )
    obj = existing.scalar_one_or_none()

    if obj is None:
        obj = UserRole(user_id=user_id, role_id=role_id)
        db.add(obj)

    await db.commit()
    await db.refresh(obj)
    return _serialize_model(obj)


@router.delete("/rbac/users/{user_id}/roles/{role_id}", status_code=status.HTTP_200_OK)
async def remove_role_from_user(
    user_id: uuid.UUID,
    role_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_admin_user),
) -> Dict[str, Any]:
    """
    Remove a role from a user.
    """
    await db.execute(
        delete(UserRole).where(
            UserRole.user_id == user_id,
            UserRole.role_id == role_id,
        )
    )
    await db.commit()
    return {"detail": "Role removed from user successfully."}


@router.post("/rbac/roles/{role_id}/permissions/{permission_id}", status_code=status.HTTP_201_CREATED)
async def assign_permission_to_role(
    role_id: uuid.UUID,
    permission_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_admin_user),
) -> Dict[str, Any]:
    """
    Assign a permission to a role for React admin permission screens.
    """
    existing = await db.execute(
        select(RolePermission).where(
            RolePermission.role_id == role_id,
            RolePermission.permission_id == permission_id,
        )
    )
    obj = existing.scalar_one_or_none()

    if obj is None:
        obj = RolePermission(role_id=role_id, permission_id=permission_id)
        db.add(obj)

    await db.commit()
    await db.refresh(obj)
    return _serialize_model(obj)


@router.delete("/rbac/roles/{role_id}/permissions/{permission_id}", status_code=status.HTTP_200_OK)
async def remove_permission_from_role(
    role_id: uuid.UUID,
    permission_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
    _: User = Depends(require_admin_user),
) -> Dict[str, Any]:
    """
    Remove a permission from a role.
    """
    await db.execute(
        delete(RolePermission).where(
            RolePermission.role_id == role_id,
            RolePermission.permission_id == permission_id,
        )
    )
    await db.commit()
    return {"detail": "Permission removed from role successfully."}
