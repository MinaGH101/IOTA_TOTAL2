# src/app/api/v1/endpoints/communication.py
from typing import List
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

# Core dependencies mapping paths
from app.core.database import get_db
from app.api.v1.endpoints.auth import get_current_user
from app.crud import communication as comm_crud
from app.schemas import communication as comm_schemas

router = APIRouter()

# =====================================================================
# 1. MESSAGE THREADS & CONVERSATIONS ENDPOINTS
# =====================================================================

@router.get("/threads", response_model=List[comm_schemas.MessageThreadResponse])
async def list_my_message_threads(
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """
    Retrieves all communication channels where the active session identity
    is registered as an authorized participant. Powers the sidebar inbox navigation layout.
    """
    return await comm_crud.message_thread.get_user_threads(db, user_id=current_user.id)


@router.get("/threads/{thread_id}", response_model=comm_schemas.MessageThreadDetailResponse)
async def get_thread_chat_history(
    thread_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """
    Returns the complete message thread context alongside its full, 
    sequential text message ledger history to fill the active chat window view.
    """
    # 1. Verify that the thread context exists
    thread_obj = await comm_crud.message_thread.get(db, id=thread_id)
    if not thread_obj or thread_obj.is_archived:
        raise HTTPException(status_code=404, detail="The requested message room or workspace could not be found.")

    # 2. Access control check: ensure the user is explicitly mapped onto this specific chat participant pool
    user_is_participant = any(p.user_id == current_user.id for p in thread_obj.participants)
    if not user_is_participant and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access Denied: You are not authorized to view or join this conversation channel."
        )

    # 3. Append historical chat layers dynamically using CRUD adapters
    thread_messages = await comm_crud.message.get_thread_history(db, thread_id=thread_id)
    
    # Map raw queries to match custom schema detail model shapes
    detail_response = comm_schemas.MessageThreadDetailResponse.from_orm(thread_obj)
    detail_response.messages = thread_messages
    return detail_response


@router.post("/messages", response_model=comm_schemas.MessageResponse, status_code=status.HTTP_201_CREATED)
async def send_reply_message(
    message_in: comm_schemas.MessageCreate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """
    Appends a fresh message into a thread context. 
    Verifies channel access properties before compiling the entity entry to disk.
    """
    thread_obj = await comm_crud.message_thread.get(db, id=message_in.thread_id)
    if not thread_obj:
        raise HTTPException(status_code=404, detail="Target message thread index context not found.")

    # Access security check matching thread participant map
    user_is_participant = any(p.user_id == current_user.id for p in thread_obj.participants)
    if not user_is_participant and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access Denied: You cannot transmit data packets into a communication thread you do not belong to."
        )

    return await comm_crud.message.send_message(db, obj_in=message_in, sender_id=current_user.id)


# =====================================================================
# 2. SYSTEM IN-APP NOTIFICATIONS ALERT STREAM ENDPOINTS
# =====================================================================

@router.get("/notifications", response_model=List[comm_schemas.NotificationResponse])
async def list_my_unread_notifications(
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """
    Queries all active, unread notification alerts assigned to the logged-in user profile.
    Feeds the dropdown badge bell counter component on the header bar.
    """
    return await comm_crud.notification.get_unread_by_user(db, user_id=current_user.id)


@router.put("/notifications/mark-all-read", status_code=status.HTTP_200_OK)
async def batch_acknowledge_all_alerts(
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """ Clears all unread warning badges across the calling customer workspace in a single transaction loop. """
    acknowledged_count = await comm_crud.notification.mark_all_as_read(db, user_id=current_user.id)
    return {"status": "success", "message": f"Successfully acknowledged {acknowledged_count} notification alerts."}


@router.put("/notifications/{notification_id}", response_model=comm_schemas.NotificationResponse)
async def acknowledge_single_alert(
    notification_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """ Toggles the read state property on a unique workspace notification record. """
    notification_obj = await comm_crud.notification.get(db, id=notification_id)
    if not notification_obj:
        raise HTTPException(status_code=404, detail="The targeted system notification entry could not be isolated.")

    if notification_obj.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access Denied: Cannot modify properties of a workspace alert belonging to another account sequence."
        )

    return await comm_crud.notification.update(db, db_obj=notification_obj, obj_in={"is_read": True})