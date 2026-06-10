import html
from decimal import Decimal
from datetime import date
from fastapi import FastAPI
from starlette.datastructures import UploadFile as StarletteUploadFile
from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from starlette.requests import Request
from starlette.responses import HTMLResponse, RedirectResponse

from sqladmin import Admin, ModelView, BaseView, expose

from app.core.database import engine

from app.models.auth import User, Role, Permission, UserSession, Profile
from app.models.projects import (
    iotaProject,
    ClientProject,
    ProjectTemplate,
    ProjectTemplateField,
    ProjectFieldDefinition,
    ProjectFieldValue,
)
from app.models.media import MediaAsset
from app.api.v1.endpoints.media import create_media_asset_from_upload_file
from app.models.cms import iotaService, Article, NewsItem
from app.models.communication import MessageThread, Message, Notification
from app.models.crm import Lead, ProjectInvoice, InteractionLog

from app.admin_templates import (
    create_project_template_page,
    manage_project_templates_page,
    edit_project_template_page,
    create_client_project_page,
)


def user_label(user: User | None) -> str:
    if not user:
        return ""
    return getattr(user, "email", None) or str(user.id)


def media_label(asset: MediaAsset | None) -> str:
    if not asset:
        return ""
    return asset.original_name or asset.file_name or str(asset.id)


def media_option_search_fields():
    return ("original_name", "file_name", "alt_text", "mime_type")


def parse_field_value(field_type: str, raw):
    if raw is None:
        return None

    if field_type == "boolean":
        return raw in ["1", "true", "True", "on", "yes"]

    if field_type == "integer":
        if raw == "":
            return None
        return int(raw)

    if field_type == "float":
        if raw == "":
            return None
        return float(raw)

    if field_type == "multi_select":
        if isinstance(raw, list):
            return raw
        if raw == "":
            return []
        return [raw]

    if field_type == "date":
        if raw == "":
            return None
        return raw

    return raw


def render_select_options(options_list) -> str:
    options_html = ""

    for option in options_list or []:
        if isinstance(option, dict):
            value = (
                option.get("value")
                or option.get("key")
                or option.get("label")
                or option.get("name")
                or ""
            )
            label = (
                option.get("label")
                or option.get("name")
                or option.get("value")
                or option.get("key")
                or value
            )
        else:
            value = str(option)
            label = str(option)

        options_html += (
            f'<option value="{html.escape(str(value))}">'
            f'{html.escape(str(label))}'
            f'</option>'
        )

    return options_html


def render_field_input(field: ProjectFieldDefinition) -> str:
    field_id = html.escape(str(field.id))
    field_label = html.escape(field.label)
    field_key = html.escape(field.key)
    field_type = field.field_type.value
    placeholder = html.escape(field.placeholder or "")
    help_text = html.escape(field.help_text or "")
    required = "required" if field.required else ""
    required_mark = " *" if field.required else ""
    name = f"field_{field_id}"

    if field_type == "long_text":
        input_html = f"""
        <textarea name="{name}" placeholder="{placeholder}" {required}></textarea>
        """

    elif field_type == "boolean":
        input_html = f"""
        <label class="inline-check">
            <input type="checkbox" name="{name}" value="1">
            Yes
        </label>
        """

    elif field_type == "integer":
        input_html = f"""
        <input type="number" step="1" name="{name}" placeholder="{placeholder}" {required}>
        """

    elif field_type == "float":
        input_html = f"""
        <input type="number" step="any" name="{name}" placeholder="{placeholder}" {required}>
        """

    elif field_type == "date":
        input_html = f"""
        <input type="date" name="{name}" {required}>
        """

    elif field_type == "select":
        options = render_select_options(field.options)
        input_html = f"""
        <select name="{name}" {required}>
            <option value="">Select</option>
            {options}
        </select>
        """

    elif field_type == "multi_select":
        options = render_select_options(field.options)
        input_html = f"""
        <select name="{name}" multiple {required}>
            {options}
        </select>
        """

    elif field_type == "url":
        input_html = f"""
        <input type="url" name="{name}" placeholder="{placeholder}" {required}>
        """

    elif field_type == "email":
        input_html = f"""
        <input type="email" name="{name}" placeholder="{placeholder}" {required}>
        """

    else:
        input_html = f"""
        <input type="text" name="{name}" placeholder="{placeholder}" {required}>
        """

    return f"""
    <div class="field-card">
        <label>{field_label} <span class="field-key">({field_key})</span>{required_mark}</label>
        {input_html}
        <div class="field-meta">{html.escape(field_type)} · filled by {html.escape(field.filled_by.value)}</div>
        {f'<div class="field-help">{help_text}</div>' if help_text else ''}
    </div>
    """


def render_template_field_checkbox(field: ProjectFieldDefinition, checked: bool = False) -> str:
    checked_attr = "checked" if checked else ""
    required_badge = "Required" if field.required else "Optional"
    global_badge = "Global" if field.is_global else "Owner field"

    return f"""
    <label class="field-check-card">
        <input type="checkbox" name="field_ids" value="{html.escape(str(field.id))}" {checked_attr}>
        <div>
            <div class="field-title">
                {html.escape(field.label)}
                <span class="field-key">({html.escape(field.key)})</span>
            </div>
            <div class="field-meta">
                {html.escape(field.field_type.value)} · {required_badge} · filled by {html.escape(field.filled_by.value)} · {global_badge}
            </div>
            {f'<div class="field-help">{html.escape(field.help_text)}</div>' if field.help_text else ''}
            {f'<div class="field-placeholder">Placeholder: {html.escape(field.placeholder)}</div>' if field.placeholder else ''}
        </div>
    </label>
    """


class ManageProjectTemplatesAdmin(BaseView):
    name = "Manage Project Templates"
    icon = "fa-solid fa-table-list"
    category = "Projects"

    @expose("/project-templates", methods=["GET"])
    async def list_project_templates(self, request: Request):
        async with AsyncSession(engine) as session:
            result = await session.execute(
                select(ProjectTemplate)
                .options(selectinload(ProjectTemplate.field_definitions))
                .order_by(ProjectTemplate.created_at.desc())
            )
            templates = result.scalars().unique().all()

            rows = ""

            for template in templates:
                template_id = html.escape(str(template.id))

                fields_text = ", ".join(
                    f"{field.label} ({field.key})"
                    for field in template.field_definitions
                ) or "No fields"

                rows += f"""
                <tr>
                    <td>{html.escape(template.name)}</td>
                    <td>{html.escape(template.description or "")}</td>
                    <td>{html.escape(fields_text)}</td>
                    <td>{"Yes" if template.is_active else "No"}</td>
                    <td>{"Yes" if template.is_preset else "No"}</td>
                    <td class="actions">
                        <a class="btn small" href="/admin/project-templates-edit?template_id={template_id}">Edit</a>

                        <form method="post" action="/admin/project-templates-delete" style="display:inline;">
                            <input type="hidden" name="template_id" value="{template_id}">
                            <button class="btn danger small" type="submit" onclick="return confirm('Delete this template?')">
                                Delete
                            </button>
                        </form>
                    </td>
                </tr>
                """

            if not rows:
                rows = """
                <tr>
                    <td colspan="6" class="empty-cell">No templates created yet.</td>
                </tr>
                """

            return HTMLResponse(manage_project_templates_page(rows))

    @expose("/project-templates-edit", methods=["GET", "POST"])
    async def edit_project_template(self, request: Request):
        if request.method == "POST":
            form = await request.form()
            template_id = form.get("template_id")
        else:
            template_id = request.query_params.get("template_id")

        if not template_id:
            return HTMLResponse("Missing template id", status_code=400)

        async with AsyncSession(engine) as session:
            template_result = await session.execute(
                select(ProjectTemplate)
                .options(selectinload(ProjectTemplate.field_definitions))
                .where(ProjectTemplate.id == template_id)
            )
            template = template_result.scalars().unique().one_or_none()

            if not template:
                return HTMLResponse("Template not found", status_code=404)

            if request.method == "POST":
                form = await request.form()

                template.name = str(form.get("name"))
                template.description = form.get("description") or None
                template.is_active = bool(form.get("is_active"))
                template.is_preset = bool(form.get("is_preset"))

                await session.execute(
                    delete(ProjectTemplateField).where(
                        ProjectTemplateField.template_id == template.id
                    )
                )

                selected_field_ids = form.getlist("field_ids")

                for index, field_id in enumerate(selected_field_ids):
                    session.add(
                        ProjectTemplateField(
                            template_id=template.id,
                            field_id=field_id,
                            sort_order=index,
                        )
                    )

                await session.commit()

                return RedirectResponse(
                    url="/admin/project-templates",
                    status_code=303,
                )

            fields_result = await session.execute(
                select(ProjectFieldDefinition)
                .where(ProjectFieldDefinition.is_active == True)
                .order_by(ProjectFieldDefinition.label)
            )
            fields = fields_result.scalars().all()

            selected_ids = {str(field.id) for field in template.field_definitions}

            field_cards = ""

            for field in fields:
                field_cards += render_template_field_checkbox(
                    field=field,
                    checked=str(field.id) in selected_ids,
                )

            if not field_cards:
                field_cards = """
                <div class="empty">
                    No active fields found. Create fields first from Project Fields.
                </div>
                """

            active_checked = "checked" if template.is_active else ""
            preset_checked = "checked" if template.is_preset else ""

            page = edit_project_template_page(
                template_name=template.name,
                template_description=template.description or "",
                active_checked=active_checked,
                preset_checked=preset_checked,
                field_cards=field_cards,
            )

            page = page.replace(
                '<form method="post">',
                f'<form method="post"><input type="hidden" name="template_id" value="{html.escape(str(template.id))}">',
                1,
            )

            return HTMLResponse(page)

    @expose("/project-templates-delete", methods=["POST"])
    async def delete_project_template(self, request: Request):
        form = await request.form()
        template_id = form.get("template_id")

        if not template_id:
            return HTMLResponse("Missing template id", status_code=400)

        async with AsyncSession(engine) as session:
            result = await session.execute(
                select(ProjectTemplate).where(ProjectTemplate.id == template_id)
            )
            template = result.scalar_one_or_none()

            if template:
                await session.delete(template)
                await session.commit()

        return RedirectResponse(
            url="/admin/project-templates",
            status_code=303,
        )


class CreateProjectTemplateAdmin(BaseView):
    name = "Create Project Template"
    icon = "fa-solid fa-layer-group"
    category = "Projects"

    @expose("/create-project-template", methods=["GET", "POST"])
    async def create_project_template(self, request: Request):
        async with AsyncSession(engine) as session:
            if request.method == "POST":
                form = await request.form()

                template = ProjectTemplate(
                    name=str(form.get("name")),
                    description=form.get("description") or None,
                    is_preset=bool(form.get("is_preset")),
                    is_active=bool(form.get("is_active")),
                )

                session.add(template)
                await session.flush()

                selected_field_ids = form.getlist("field_ids")

                for index, field_id in enumerate(selected_field_ids):
                    session.add(
                        ProjectTemplateField(
                            template_id=template.id,
                            field_id=field_id,
                            sort_order=index,
                        )
                    )

                await session.commit()

                return RedirectResponse(
                    url="/admin/project-templates",
                    status_code=303,
                )

            fields_result = await session.execute(
                select(ProjectFieldDefinition)
                .where(ProjectFieldDefinition.is_active == True)
                .order_by(ProjectFieldDefinition.label)
            )
            fields = fields_result.scalars().all()

            field_cards = ""

            for field in fields:
                field_cards += render_template_field_checkbox(field)

            if not field_cards:
                field_cards = """
                <div class="empty">
                    No active fields found. Create fields first from Project Fields.
                </div>
                """

            return HTMLResponse(create_project_template_page(field_cards))


class CreateClientProjectAdmin(BaseView):
    name = "Create Client Project"
    icon = "fa-solid fa-square-plus"
    category = "Projects"

    @expose("/create-client-project", methods=["GET", "POST"])
    async def create_client_project(self, request: Request):
        async with AsyncSession(engine) as session:
            if request.method == "POST":
                form = await request.form()

                template_id_raw = form.get("template_id") or None
                employee_id_raw = form.get("employee_id") or None
                end_date_raw = form.get("end_date") or None

                project = ClientProject(
                    name=str(form.get("name")),
                    slug=str(form.get("slug")),
                    client_id=form.get("client_id"),
                    employee_id=employee_id_raw,
                    template_id=template_id_raw,
                    start_date=date.fromisoformat(str(form.get("start_date"))),
                    end_date=date.fromisoformat(str(end_date_raw)) if end_date_raw else None,
                    location=form.get("location") or None,
                    people_involved_count=int(form.get("people_involved_count") or 1),
                    total_budget=Decimal(str(form.get("total_budget") or "0")),
                    amount_paid=Decimal(str(form.get("amount_paid") or "0")),
                    current_state=form.get("current_state") or "planning",
                    action_needed_by_user=bool(form.get("action_needed_by_user")),
                    phases=[],
                )

                session.add(project)
                await session.flush()

                if template_id_raw:
                    result = await session.execute(
                        select(ProjectTemplate)
                        .options(selectinload(ProjectTemplate.field_definitions))
                        .where(ProjectTemplate.id == template_id_raw)
                    )
                    template = result.scalar_one_or_none()

                    if template:
                        for field in template.field_definitions:
                            input_name = f"field_{field.id}"

                            if field.field_type.value == "multi_select":
                                raw_value = form.getlist(input_name)
                            else:
                                raw_value = form.get(input_name)

                            parsed_value = parse_field_value(field.field_type.value, raw_value)

                            session.add(
                                ProjectFieldValue(
                                    project_id=project.id,
                                    field_id=field.id,
                                    value={
                                        "key": field.key,
                                        "label": field.label,
                                        "field_type": field.field_type.value,
                                        "value": parsed_value,
                                    },
                                )
                            )

                await session.commit()

                return RedirectResponse(
                    url="/admin",
                    status_code=303,
                )

            users_result = await session.execute(select(User).order_by(User.email))
            users = users_result.scalars().all()

            templates_result = await session.execute(
                select(ProjectTemplate)
                .options(selectinload(ProjectTemplate.field_definitions))
                .where(ProjectTemplate.is_active == True)
                .order_by(ProjectTemplate.name)
            )
            templates = templates_result.scalars().unique().all()

            user_options = "\n".join(
                f'<option value="{html.escape(str(user.id))}">{html.escape(user_label(user))}</option>'
                for user in users
            )

            employee_options = '<option value="">No employee assigned</option>\n' + user_options

            template_options = '<option value="">No template</option>\n' + "\n".join(
                f'<option value="{html.escape(str(template.id))}">{html.escape(template.name)}</option>'
                for template in templates
            )

            template_field_blocks = ""

            for template in templates:
                fields_html = ""

                for field in template.field_definitions:
                    if field.is_active:
                        fields_html += render_field_input(field)

                if not fields_html:
                    fields_html = '<div class="empty">This template has no active fields.</div>'

                template_field_blocks += f"""
                <div class="template-field-group" data-template-id="{html.escape(str(template.id))}" style="display:none;">
                    <h3>{html.escape(template.name)} Fields</h3>
                    {fields_html}
                </div>
                """

            return HTMLResponse(
                create_client_project_page(
                    user_options=user_options,
                    employee_options=employee_options,
                    template_options=template_options,
                    template_field_blocks=template_field_blocks,
                )
            )


class UserAdmin(ModelView, model=User):
    column_list = [User.email, User.is_active, User.created_at]
    column_searchable_list = [User.email]

    form_columns = [
        User.email,
        User.hashed_password,
        User.is_active,
        "roles",
    ]

    form_ajax_refs = {
        "roles": {
            "fields": ("name", "slug"),
            "page_size": 20,
        },
    }

    icon = "fa-solid fa-user"


class ProfileAdmin(ModelView, model=Profile):
    column_list = [Profile.first_name, Profile.last_name, Profile.iota_name]
    column_searchable_list = [Profile.last_name, Profile.iota_name]
    icon = "fa-solid fa-id-card"


class RoleAdmin(ModelView, model=Role):
    column_list = [Role.name, Role.slug]
    column_searchable_list = [Role.name, Role.slug]

    form_columns = [
        Role.name,
        Role.slug,
        "permissions",
    ]

    form_ajax_refs = {
        "permissions": {
            "fields": ("name", "slug"),
            "page_size": 20,
        },
    }

    icon = "fa-solid fa-users-gear"


class PermissionAdmin(ModelView, model=Permission):
    column_list = [Permission.name, Permission.slug]
    column_searchable_list = [Permission.slug, Permission.name]

    form_columns = [
        Permission.name,
        Permission.slug,
    ]

    icon = "fa-solid fa-key"


class UserSessionAdmin(ModelView, model=UserSession):
    column_list = [UserSession.user_id, UserSession.ip_address, UserSession.expires_at]
    icon = "fa-solid fa-shield-halved"


class UploadMediaAdmin(BaseView):
    name = "Upload Media"
    icon = "fa-solid fa-cloud-arrow-up"
    category = "Media"

    @expose("/upload-media", methods=["GET", "POST"])
    async def upload_media(self, request: Request):
        if request.method == "POST":
            form = await request.form()
            upload = form.get("file")
            alt_text = str(form.get("alt_text") or "").strip() or None

            if not isinstance(upload, StarletteUploadFile) or not upload.filename:
                return HTMLResponse("Missing upload file.", status_code=400)

            async with AsyncSession(engine) as session:
                asset = await create_media_asset_from_upload_file(
                    file=upload,
                    db=session,
                    uploader_id=None,
                    alt_text=alt_text,
                )

                return HTMLResponse(
                    f"""
                    <div style="max-width: 760px; margin: 40px auto; font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;">
                        <h1>Media uploaded</h1>
                        <p><strong>Name:</strong> {html.escape(asset.original_name)}</p>
                        <p><strong>Type:</strong> {html.escape(asset.mime_type)}</p>
                        <p><strong>Size:</strong> {asset.file_size} bytes</p>
                        <p><strong>URL:</strong> {html.escape(asset.file_url)}</p>
                        <p><strong>ID:</strong> {html.escape(str(asset.id))}</p>
                        <p style="display:flex; gap: 10px; margin-top: 24px;">
                            <a href="/admin/upload-media" style="padding:10px 14px; background:#111827; color:white; border-radius:8px; text-decoration:none;">Upload another</a>
                            <a href="/admin/mediaasset/list" style="padding:10px 14px; border:1px solid #d1d5db; color:#111827; border-radius:8px; text-decoration:none;">View Media Assets</a>
                        </p>
                    </div>
                    """
                )

        return HTMLResponse(
            """
            <div style="max-width: 760px; margin: 40px auto; font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;">
                <h1>Upload Media Asset</h1>
                <p style="color:#4b5563; line-height:1.6;">
                    Choose a file here. The system will automatically fill file name, original name,
                    URL, storage provider, MIME type, file size, image width/height when available,
                    and metadata. You can edit the alt text later from Media Assets.
                </p>
                <form method="post" enctype="multipart/form-data" style="margin-top:24px; display:grid; gap:16px;">
                    <label style="display:grid; gap:8px;">
                        <strong>File</strong>
                        <input type="file" name="file" required style="padding:12px; border:1px solid #d1d5db; border-radius:8px;">
                    </label>
                    <label style="display:grid; gap:8px;">
                        <strong>Alt text / label</strong>
                        <input type="text" name="alt_text" placeholder="Optional. If empty, generated from file name." style="padding:12px; border:1px solid #d1d5db; border-radius:8px;">
                    </label>
                    <button type="submit" style="padding:12px 16px; background:#111827; color:white; border:0; border-radius:8px; cursor:pointer; width:fit-content;">
                        Upload and create media asset
                    </button>
                </form>
            </div>
            """
        )


class MediaAdmin(ModelView, model=MediaAsset):
    name = "Media Asset"
    name_plural = "Media Assets"
    category = "Media"

    can_create = False
    can_edit = True
    can_delete = True

    column_list = [
        MediaAsset.original_name,
        MediaAsset.file_name,
        MediaAsset.mime_type,
        MediaAsset.file_size,
        MediaAsset.width,
        MediaAsset.height,
        MediaAsset.alt_text,
        MediaAsset.created_at,
    ]
    column_searchable_list = [
        MediaAsset.original_name,
        MediaAsset.file_name,
        MediaAsset.mime_type,
        MediaAsset.alt_text,
    ]
    column_sortable_list = [
        MediaAsset.original_name,
        MediaAsset.mime_type,
        MediaAsset.file_size,
        MediaAsset.created_at,
    ]
    form_columns = [MediaAsset.alt_text]
    icon = "fa-solid fa-image"


class iotaProjectAdmin(ModelView, model=iotaProject):
    column_list = [
        iotaProject.title,
        iotaProject.slug,
        "cover_image",
        iotaProject.is_featured,
        iotaProject.is_published,
    ]
    column_searchable_list = [iotaProject.title, iotaProject.slug]
    column_formatters = {
        "cover_image": lambda model, attr: media_label(model.cover_image),
    }
    form_columns = [
        iotaProject.title,
        iotaProject.slug,
        iotaProject.description,
        "cover_image",
        iotaProject.content_blocks,
        iotaProject.completion_date,
        iotaProject.is_featured,
        iotaProject.is_published,
        iotaProject.seo_title,
        iotaProject.seo_description,
    ]
    form_ajax_refs = {
        "cover_image": {
            "fields": media_option_search_fields(),
            "page_size": 20,
        },
    }
    icon = "fa-solid fa-briefcase"


class ClientProjectAdmin(ModelView, model=ClientProject):
    name = "Client Project"
    name_plural = "Client Projects"

    column_list = [
        ClientProject.name,
        ClientProject.slug,
        "client",
        "assigned_employee",
        "template",
        ClientProject.current_state,
        ClientProject.total_budget,
        ClientProject.created_at,
    ]

    column_searchable_list = [
        ClientProject.name,
        ClientProject.slug,
        ClientProject.current_state,
    ]

    column_sortable_list = [
        ClientProject.name,
        ClientProject.current_state,
        ClientProject.total_budget,
        ClientProject.created_at,
    ]

    form_columns = [
        ClientProject.name,
        ClientProject.slug,
        "client",
        "assigned_employee",
        "template",
        ClientProject.start_date,
        ClientProject.end_date,
        ClientProject.location,
        ClientProject.people_involved_count,
        ClientProject.total_budget,
        ClientProject.amount_paid,
        ClientProject.current_state,
        ClientProject.action_needed_by_user,
    ]

    column_formatters = {
        "client": lambda model, attr: user_label(model.client),
        "assigned_employee": lambda model, attr: user_label(model.assigned_employee),
        "template": lambda model, attr: str(model.template) if model.template else "",
    }

    form_ajax_refs = {
        "client": {
            "fields": ("email",),
            "page_size": 20,
        },
        "assigned_employee": {
            "fields": ("email",),
            "page_size": 20,
        },
        "template": {
            "fields": ("name", "description"),
            "page_size": 20,
        },
    }

    icon = "fa-solid fa-diagram-project"


class ProjectFieldDefinitionAdmin(ModelView, model=ProjectFieldDefinition):
    name = "Project Field"
    name_plural = "Project Fields"

    column_list = [
        ProjectFieldDefinition.label,
        ProjectFieldDefinition.key,
        ProjectFieldDefinition.field_type,
        ProjectFieldDefinition.required,
        ProjectFieldDefinition.filled_by,
        ProjectFieldDefinition.is_global,
        ProjectFieldDefinition.is_active,
    ]

    column_searchable_list = [
        ProjectFieldDefinition.key,
        ProjectFieldDefinition.label,
    ]

    column_sortable_list = [
        ProjectFieldDefinition.label,
        ProjectFieldDefinition.key,
        ProjectFieldDefinition.field_type,
        ProjectFieldDefinition.created_at,
    ]

    form_columns = [
        ProjectFieldDefinition.key,
        ProjectFieldDefinition.label,
        ProjectFieldDefinition.field_type,
        ProjectFieldDefinition.required,
        ProjectFieldDefinition.filled_by,
        ProjectFieldDefinition.min_value,
        ProjectFieldDefinition.max_value,
        ProjectFieldDefinition.min_length,
        ProjectFieldDefinition.max_length,
        ProjectFieldDefinition.default_value,
        ProjectFieldDefinition.options,
        ProjectFieldDefinition.help_text,
        ProjectFieldDefinition.placeholder,
        ProjectFieldDefinition.is_dashboard_filter,
        ProjectFieldDefinition.is_dashboard_metric,
        ProjectFieldDefinition.is_visible_to_client,
        ProjectFieldDefinition.is_global,
        ProjectFieldDefinition.is_active,
    ]

    icon = "fa-solid fa-list-check"


class iotaServiceAdmin(ModelView, model=iotaService):
    column_list = [iotaService.name, iotaService.slug, "cover_image", iotaService.is_active]
    column_searchable_list = [iotaService.name, iotaService.slug]
    column_formatters = {
        "cover_image": lambda model, attr: media_label(model.cover_image),
    }
    form_columns = [
        iotaService.name,
        iotaService.slug,
        iotaService.summary,
        iotaService.description,
        iotaService.icon_identifier,
        "cover_image",
        iotaService.features,
        iotaService.content_blocks,
        iotaService.seo_metadata,
        iotaService.is_active,
        iotaService.sort_order,
    ]
    form_ajax_refs = {
        "cover_image": {
            "fields": media_option_search_fields(),
            "page_size": 20,
        },
    }
    icon = "fa-solid fa-gears"


class ArticleAdmin(ModelView, model=Article):
    column_list = [Article.title, Article.category, "cover_image", Article.status, Article.published_at]
    column_searchable_list = [Article.title, Article.category]
    column_formatters = {
        "cover_image": lambda model, attr: media_label(model.cover_image),
        "author": lambda model, attr: user_label(model.author),
    }
    form_columns = [
        Article.title,
        Article.slug,
        Article.summary,
        Article.category,
        "author",
        "cover_image",
        Article.content_blocks,
        Article.seo_metadata,
        Article.tags,
        Article.status,
        Article.is_published,
        Article.published_at,
    ]
    form_ajax_refs = {
        "author": {
            "fields": ("email",),
            "page_size": 20,
        },
        "cover_image": {
            "fields": media_option_search_fields(),
            "page_size": 20,
        },
    }
    icon = "fa-solid fa-newspaper"


class NewsItemAdmin(ModelView, model=NewsItem):
    column_list = [
        NewsItem.title,
        "cover_image",
        NewsItem.is_breaking_news,
        NewsItem.is_published,
        NewsItem.published_at,
    ]
    column_searchable_list = [NewsItem.title]
    column_formatters = {
        "cover_image": lambda model, attr: media_label(model.cover_image),
    }
    form_columns = [
        NewsItem.title,
        NewsItem.slug,
        NewsItem.summary,
        "cover_image",
        NewsItem.content_blocks,
        NewsItem.seo_metadata,
        NewsItem.is_breaking_news,
        NewsItem.is_published,
        NewsItem.published_at,
    ]
    form_ajax_refs = {
        "cover_image": {
            "fields": media_option_search_fields(),
            "page_size": 20,
        },
    }
    icon = "fa-solid fa-bullhorn"


class MessageThreadAdmin(ModelView, model=MessageThread):
    column_list = [
        MessageThread.subject,
        MessageThread.project_id,
        MessageThread.is_archived,
        MessageThread.created_at,
    ]
    column_searchable_list = [MessageThread.subject]
    icon = "fa-solid fa-comments"


class MessageAdmin(ModelView, model=Message):
    column_list = [Message.thread_id, Message.sender_id, Message.created_at]
    icon = "fa-solid fa-comment-dots"


class NotificationAdmin(ModelView, model=Notification):
    column_list = [
        Notification.title,
        Notification.notification_type,
        Notification.is_read,
        Notification.created_at,
    ]
    column_searchable_list = [Notification.title]
    icon = "fa-solid fa-bell"


class LeadAdmin(ModelView, model=Lead):
    column_list = [Lead.full_name, Lead.email, Lead.status, Lead.created_at]
    column_searchable_list = [Lead.full_name, Lead.email]
    icon = "fa-solid fa-address-book"


class ProjectInvoiceAdmin(ModelView, model=ProjectInvoice):
    column_list = [
        ProjectInvoice.invoice_number,
        ProjectInvoice.amount,
        ProjectInvoice.status,
        ProjectInvoice.due_date,
    ]
    column_searchable_list = [ProjectInvoice.invoice_number]
    icon = "fa-solid fa-file-invoice-dollar"


class InteractionLogAdmin(ModelView, model=InteractionLog):
    column_list = [
        InteractionLog.interaction_type,
        InteractionLog.client_id,
        InteractionLog.created_at,
    ]
    icon = "fa-solid fa-clock-rotate-left"


def setup_admin(app: FastAPI) -> Admin:
    admin = Admin(app, engine, title="Portal Management Studio")

    admin.add_view(UserAdmin)
    admin.add_view(ProfileAdmin)
    admin.add_view(RoleAdmin)
    admin.add_view(PermissionAdmin)
    admin.add_view(UserSessionAdmin)

    admin.add_view(UploadMediaAdmin)
    admin.add_view(MediaAdmin)

    admin.add_view(iotaProjectAdmin)
    admin.add_view(ClientProjectAdmin)
    admin.add_view(CreateClientProjectAdmin)
    admin.add_view(ManageProjectTemplatesAdmin)
    admin.add_view(CreateProjectTemplateAdmin)
    admin.add_view(ProjectFieldDefinitionAdmin)

    admin.add_view(iotaServiceAdmin)
    admin.add_view(ArticleAdmin)
    admin.add_view(NewsItemAdmin)

    admin.add_view(MessageThreadAdmin)
    admin.add_view(MessageAdmin)
    admin.add_view(NotificationAdmin)

    admin.add_view(LeadAdmin)
    admin.add_view(ProjectInvoiceAdmin)
    admin.add_view(InteractionLogAdmin)

    return admin
