# src/app/main.py
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from sqladmin import Admin, ModelView
from app.admin_panel import setup_admin
from fastapi.staticfiles import StaticFiles
import os

from app.api.v1.endpoints.admin_crm import router as admin_crm_router
from app.api.v1.endpoints.admin_projects import router as admin_projects_router
from app.api.v1.endpoints.admin_resources import router as admin_resources_router
from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.cms import router as cms_router
from app.api.v1.endpoints.communication import router as communication_router
from app.api.v1.endpoints.media import router as media_router
from app.api.v1.endpoints.project_templates import router as project_templates_router
from app.api.v1.endpoints.projects import router as projects_router
from app.core.database import Base, SessionLocal, engine, get_db
from app.core.seed import seed_admin_user
from app.models.auth import Permission, Profile, Role, User, UserSession
from app.models.cms import Article, iotaService, NewsItem
from app.models.communication import Message, MessageThread, Notification
from app.models.crm import InteractionLog, Lead, ProjectInvoice
from app.models.media import MediaAsset
from app.models.projects import ClientProject, iotaProject

from fastapi.middleware.cors import CORSMiddleware



@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create metadata and seed the default admin account at startup."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with SessionLocal() as session:
        await seed_admin_user(session)

    yield


app = FastAPI(
    title="Enterprise Corporate Portal & CMS API",
    description=(
        "Production-ready FastAPI backend supporting an open corporate website "
        "and private client workspace panel with RBAC security structures."
    ),
    version="1.0.0",
    lifespan=lifespan,
)

origins = [
    "http://localhost:5173",
    "http://0.0.0.0:5173",
    "http://127.0.0.1:5173",
    "http://localhost:5174",
    "http://127.0.0.1:5174",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")

# ---------------------------------------------------------------------
# API routers shown in /docs
# ---------------------------------------------------------------------
app.include_router(auth_router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(admin_crm_router, prefix="/api/v1/admin", tags=["Admin / Users & CRM"])
app.include_router(admin_resources_router, prefix="/api/v1/admin", tags=["Admin / Resources"])
app.include_router(admin_projects_router, prefix="/api/v1/admin/projects", tags=["Admin / Projects"])
app.include_router(media_router, prefix="/api/v1/media", tags=["Media Management"])
app.include_router(projects_router, prefix="/api/v1/projects", tags=["Project Workspaces & Portfolios"])
app.include_router(cms_router, prefix="/api/v1/cms", tags=["Corporate CMS"])
app.include_router(project_templates_router, prefix="/api/v1/project-templates", tags=["Project Templates"])
app.include_router(communication_router, prefix="/api/v1/communication", tags=["Portal Communication"])

# ---------------------------------------------------------------------
# SQLAdmin panel shown at /admin. These views do not appear in /docs.
# ---------------------------------------------------------------------
# admin = Admin(app, engine, title="Portal Management Studio")


# class UserAdmin(ModelView, model=User):
#     column_list = [User.id, User.email, User.is_active, User.created_at]
#     column_searchable_list = [User.email]
#     icon = "fa-solid fa-user"


# class ProfileAdmin(ModelView, model=Profile):
#     column_list = [Profile.first_name, Profile.last_name, Profile.iota_name]
#     column_searchable_list = [Profile.last_name, Profile.iota_name]
#     icon = "fa-solid fa-id-card"


# class RoleAdmin(ModelView, model=Role):
#     column_list = [Role.id, Role.name, Role.slug]
#     column_searchable_list = [Role.name]
#     icon = "fa-solid fa-users-gear"


# class PermissionAdmin(ModelView, model=Permission):
#     column_list = [Permission.id, Permission.name, Permission.slug]
#     column_searchable_list = [Permission.slug]
#     icon = "fa-solid fa-key"


# class UserSessionAdmin(ModelView, model=UserSession):
#     column_list = [UserSession.id, UserSession.user_id, UserSession.ip_address, UserSession.expires_at]
#     icon = "fa-solid fa-shield-halved"


# class MediaAdmin(ModelView, model=MediaAsset):
#     column_list = [MediaAsset.file_name, MediaAsset.mime_type, MediaAsset.file_size]
#     icon = "fa-solid fa-image"


# class iotaProjectAdmin(ModelView, model=iotaProject):
#     column_list = [
#         iotaProject.title,
#         iotaProject.slug,
#         iotaProject.is_featured,
#         iotaProject.is_published,
#         iotaProject.completion_date,
#     ]
#     column_searchable_list = [iotaProject.title, iotaProject.slug]
#     icon = "fa-solid fa-briefcase"


# class ClientProjectAdmin(ModelView, model=ClientProject):
#     column_list = [
#         ClientProject.name,
#         ClientProject.current_state,
#         ClientProject.action_needed_by_user,
#         ClientProject.total_budget,
#     ]
#     column_searchable_list = [ClientProject.name, ClientProject.slug]
#     icon = "fa-solid fa-diagram-project"


# class iotaServiceAdmin(ModelView, model=iotaService):
#     column_list = [iotaService.name, iotaService.slug, iotaService.is_active]
#     column_searchable_list = [iotaService.name, iotaService.slug]
#     icon = "fa-solid fa-gears"


# class ArticleAdmin(ModelView, model=Article):
#     column_list = [Article.title, Article.category, Article.status, Article.published_at]
#     column_searchable_list = [Article.title, Article.category]
#     icon = "fa-solid fa-newspaper"


# class NewsItemAdmin(ModelView, model=NewsItem):
#     column_list = [NewsItem.title, NewsItem.is_breaking_news, NewsItem.is_published, NewsItem.published_at]
#     column_searchable_list = [NewsItem.title]
#     icon = "fa-solid fa-bullhorn"


# class MessageThreadAdmin(ModelView, model=MessageThread):
#     column_list = [MessageThread.id, MessageThread.subject, MessageThread.is_archived, MessageThread.created_at]
#     column_searchable_list = [MessageThread.subject]
#     icon = "fa-solid fa-comments"


# class MessageAdmin(ModelView, model=Message):
#     column_list = [Message.id, Message.thread_id, Message.sender_id, Message.created_at]
#     icon = "fa-solid fa-comment-dots"


# class NotificationAdmin(ModelView, model=Notification):
#     column_list = [Notification.title, Notification.notification_type, Notification.is_read, Notification.created_at]
#     column_searchable_list = [Notification.title]
#     icon = "fa-solid fa-bell"


# class LeadAdmin(ModelView, model=Lead):
#     column_list = [Lead.full_name, Lead.email, Lead.status, Lead.created_at]
#     column_searchable_list = [Lead.full_name, Lead.email]
#     icon = "fa-solid fa-address-book"


# class ProjectInvoiceAdmin(ModelView, model=ProjectInvoice):
#     column_list = [ProjectInvoice.invoice_number, ProjectInvoice.amount, ProjectInvoice.status, ProjectInvoice.due_date]
#     column_searchable_list = [ProjectInvoice.invoice_number]
#     icon = "fa-solid fa-file-invoice-dollar"


# class InteractionLogAdmin(ModelView, model=InteractionLog):
#     column_list = [InteractionLog.interaction_type, InteractionLog.client_id, InteractionLog.created_at]
#     icon = "fa-solid fa-clock-rotate-left"


# admin.add_view(UserAdmin)
# admin.add_view(ProfileAdmin)
# admin.add_view(RoleAdmin)
# admin.add_view(PermissionAdmin)
# admin.add_view(UserSessionAdmin)
# admin.add_view(MediaAdmin)
# admin.add_view(iotaProjectAdmin)
# admin.add_view(ClientProjectAdmin)
# admin.add_view(iotaServiceAdmin)
# admin.add_view(ArticleAdmin)
# admin.add_view(NewsItemAdmin)
# admin.add_view(MessageThreadAdmin)
# admin.add_view(MessageAdmin)
# admin.add_view(NotificationAdmin)
# admin.add_view(LeadAdmin)
# admin.add_view(ProjectInvoiceAdmin)
# admin.add_view(InteractionLogAdmin)


setup_admin(app)

@app.get("/", tags=["Health"])
def health_check():
    """Standard service readiness monitoring endpoint."""
    return {"status": "healthy"}


@app.get("/test-db", tags=["Health"])
async def test_db_connection(db: AsyncSession = Depends(get_db)):
    """Verifies database connectivity."""
    result = await db.execute(text("SELECT version();"))
    version = result.scalar()
    return {"status": "connected", "database_version": version}
