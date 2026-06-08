# src/app/models/base.py

# 1. Import the foundational database metadata object
from app.core.database import Base

# 2. Import every module class to force SQLAlchemy registry caching
from app.models.auth import User, Profile
from app.models.media import MediaAsset
from app.models.projects import iotaProject, ClientProject
from app.models.cms import iotaService, Article, NewsItem
from app.models.communication import MessageThread, ThreadParticipant, Message, Notification
from app.models.crm import Lead, ProjectInvoice, InteractionLog

# 3. Explicitly group all objects inside __all__ 
# This prevents code linters (like Flake8 or Pyright) from flagging these imports as "unused".
__all__ = [
    "Base",
    "User",
    "Profile",
    "MediaAsset",
    "iotaProject",
    "ClientProject",
    "iotaService",
    "Article",
    "NewsItem",
    "MessageThread",
    "ThreadParticipant",
    "Message",
    "Notification",
    "Lead",
    "ProjectInvoice",
    "InteractionLog",
]