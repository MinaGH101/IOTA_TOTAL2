# src/app/schemas/auth.py
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from uuid import UUID
from datetime import datetime
from typing import Optional, List

# =====================================================================
# 1. PROFILE SCHEMAS
# =====================================================================

class ProfileBase(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    phone_number: Optional[str] = Field(None, max_length=50)
    iota_name: Optional[str] = Field(None, max_length=255)
    address: Optional[str] = None

class ProfileUpdate(BaseModel):
    first_name: Optional[str] = Field(None, min_length=1, max_length=100)
    last_name: Optional[str] = Field(None, min_length=1, max_length=100)
    phone_number: Optional[str] = Field(None, max_length=50)
    iota_name: Optional[str] = Field(None, max_length=255)
    address: Optional[str] = None

class ProfileResponse(ProfileBase):
    id: UUID
    user_id: UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

# =====================================================================
# 2. ROLE & PERMISSION SCHEMAS (RBAC)
# =====================================================================

class PermissionResponse(BaseModel):
    id: UUID
    name: str
    slug: str

    model_config = ConfigDict(from_attributes=True)

class RoleResponse(BaseModel):
    id: UUID
    name: str
    slug: str
    permissions: List[PermissionResponse] = []

    model_config = ConfigDict(from_attributes=True)

# =====================================================================
# 3. USER ACCOUNT SCHEMAS
# =====================================================================

class UserRegister(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8, description="Password must be at least 8 characters long")
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    phone_number: Optional[str] = None
    iota_name: Optional[str] = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserPasswordUpdate(BaseModel):
    current_password: str
    new_password: str = Field(..., min_length=8)

class UserResponse(BaseModel):
    id: UUID
    email: EmailStr
    is_active: bool
    created_at: datetime
    updated_at: datetime
    roles: List[RoleResponse] = []

    model_config = ConfigDict(from_attributes=True)

class UserMeResponse(BaseModel):
    id: UUID
    email: EmailStr
    is_active: bool
    profile: Optional[ProfileResponse] = None
    roles: List[RoleResponse] = []

    model_config = ConfigDict(from_attributes=True)

class UserBasicResponse(BaseModel):
    id: UUID
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)

# =====================================================================
# 4. TOKEN & SESSION SCHEMAS
# =====================================================================

class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class TokenPayload(BaseModel):
    sub: Optional[str] = None  # Holds the User ID string representation
    exp: Optional[int] = None

class UserSessionResponse(BaseModel):
    id: UUID
    user_id: UUID
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None
    expires_at: datetime
    created_at: datetime
    is_revoked: bool

    model_config = ConfigDict(from_attributes=True)
