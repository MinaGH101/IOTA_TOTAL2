# src/app/api/v1/endpoints/users.py
from fastapi import APIRouter, Depends

from app.api.v1.endpoints.auth import get_current_user
from app.models.auth import User
from app.schemas.auth import UserMeResponse

router = APIRouter()


@router.get("/me", response_model=UserMeResponse)
async def read_user_me(current_user: User = Depends(get_current_user)):
    """Compatibility /me endpoint. Authentication is delegated to auth.py only."""
    return current_user
