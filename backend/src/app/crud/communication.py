# src/app/crud/communication.py
from typing import List, Optional, Any
from uuid import UUID
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import and_, func
from sqlalchemy.orm import selectinload

from app.crud.base import CRUDBase
from app.models.communication import MessageThread, ThreadParticipant, Message, Notification
from app.schemas.communication import MessageCreate, NotificationCreate


class CRUDMessageThread(CRUDBase[MessageThread, Any, Any]):
    """
    Database driver managing communication context channels.
    """

    async def create_thread_with_participants(
        self, db: AsyncSession, *, subject: str, project_id: Optional[UUID] = None, participant_ids: List[UUID]
    ) -> MessageThread:
        """
        Transactional engine routing wrapper that spins up a message thread 
        and securely signs all targeted participant mappings into the access matrix.
        """
        # 1. Initialize Thread Entry
        db_thread = MessageThread(subject=subject, project_id=project_id)
        db.add(db_thread)
        await db.flush()  # Capture Thread UUID before committing

        # 2. Append all participants to the access pool
        for user_id in participant_ids:
            participant = ThreadParticipant(thread_id=db_thread.id, user_id=user_id)
            db.add(participant)

        await db.commit()
        await db.refresh(db_thread)
        return db_thread

    async def get_user_threads(self, db: AsyncSession, *, user_id: UUID) -> List[MessageThread]:
        """
        Retrieves all conversational threads where the targeted user identity 
        is registered as an active participant.
        """
        query = (
            select(MessageThread)
            .join(ThreadParticipant)
            .where(ThreadParticipant.user_id == user_id, MessageThread.is_archived == False)
            .order_by(MessageThread.updated_at.desc())
            .options(selectinload(MessageThread.participants))
        )
        result = await db.execute(query)
        return result.scalars().all()


class CRUDMessage(CRUDBase[Message, MessageCreate, Any]):
    """
    Database driver recording conversational textual payloads.
    """

    async def send_message(self, db: AsyncSession, *, obj_in: MessageCreate, sender_id: UUID) -> Message:
        """
        Appends a message chunk chronologically inside an existing thread, 
        and bumps the parent thread's timestamp to keep it at the top of the inbox.
        """
        # 1. Persist the message record row
        db_message = Message(
            thread_id=obj_in.thread_id,
            sender_id=sender_id,
            content=obj_in.content
        )
        db.add(db_message)

        # 2. Touch parent thread timestamp to trigger update hooks
        query = select(MessageThread).where(MessageThread.id == obj_in.thread_id)
        result = await db.execute(query)
        db_thread = result.scalar_one_or_none()
        if db_thread:
            db_thread.updated_at = datetime.utcnow()
            db.add(db_thread)

        await db.commit()
        await db.refresh(db_message)
        return db_message

    async def get_thread_history(self, db: AsyncSession, *, thread_id: UUID) -> List[Message]:
        """ Retrieves the entire sequential conversation ledger for a selected active thread. """
        query = (
            select(Message)
            .where(Message.thread_id == thread_id)
            .order_by(Message.created_at.asc())
            .options(selectinload(Message.sender))
        )
        result = await db.execute(query)
        return result.scalars().all()


class CRUDNotification(CRUDBase[Notification, NotificationCreate, Any]):
    """
    Database utility tracking push alerts and pipeline task triggers.
    """

    async def get_unread_by_user(self, db: AsyncSession, *, user_id: UUID) -> List[Notification]:
        """ Queries all active, unacknowledged updates assigned to the client profile. """
        query = (
            select(Notification)
            .where(and_(Notification.user_id == user_id, Notification.is_read == False))
            .order_by(Notification.created_at.desc())
        )
        result = await db.execute(query)
        return result.scalars().all()

    async def mark_all_as_read(self, db: AsyncSession, *, user_id: UUID) -> int:
        """ Clears all unread badges across a client profile workspace. """
        query = select(Notification).where(Notification.user_id == user_id, Notification.is_read == False)
        result = await db.execute(query)
        notifications = result.scalars().all()
        
        for item in notifications:
            item.is_read = True
            db.add(item)
            
        await db.commit()
        return len(notifications)


# Instantiated singletons for export throughout the layer
message_thread = CRUDMessageThread(MessageThread)
message = CRUDMessage(Message)
notification = CRUDNotification(Notification)