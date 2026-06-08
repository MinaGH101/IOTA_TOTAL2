# src/app/schemas/communication.py
from pydantic import BaseModel, ConfigDict
from typing import Optional, List
from datetime import datetime
from uuid import UUID
from app.schemas.auth import UserBasicResponse


# --- MESSAGE DATA INTERFACES ---
class MessageCreate(BaseModel):
    thread_id: UUID
    content: str

class MessageResponse(BaseModel):
    id: UUID
    thread_id: UUID
    sender_id: UUID
    content: str
    created_at: datetime
    sender: Optional[UserBasicResponse] = None

    model_config = ConfigDict(from_attributes=True)


# --- CHAT ROOM MATRIX THREAD LAYOUTS ---
class ThreadParticipantResponse(BaseModel):
    user_id: UUID
    user: Optional[UserBasicResponse] = None

    model_config = ConfigDict(from_attributes=True)


class MessageThreadResponse(BaseModel):
    id: UUID
    subject: str
    project_id: Optional[UUID] = None
    is_archived: bool
    created_at: datetime
    updated_at: datetime
    participants: List[ThreadParticipantResponse] = []

    model_config = ConfigDict(from_attributes=True)


class MessageThreadDetailResponse(MessageThreadResponse):
    messages: List[MessageResponse] = []

    model_config = ConfigDict(from_attributes=True)


# --- IN-APP ALERTS LAYOUTS ---
class NotificationCreate(BaseModel):
    user_id: UUID
    title: str
    content: str
    notification_type: str = "general" # general, message, invoice, action_required

class NotificationResponse(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    content: str
    notification_type: str
    is_read: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)