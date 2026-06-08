import html


def page_layout(title: str, body: str, max_width: int = 980) -> str:
    return f"""
<!doctype html>
<html>
<head>
    <title>{html.escape(title)}</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            padding: 32px;
            background: #f6f8fb;
        }}

        .container {{
            max-width: {max_width}px;
            margin: 0 auto;
            background: white;
            border-radius: 12px;
            padding: 28px;
            box-shadow: 0 8px 30px rgba(0,0,0,.08);
        }}

        h1 {{
            margin-top: 0;
            margin-bottom: 8px;
        }}

        .subtitle {{
            color: #667085;
            margin-bottom: 24px;
        }}

        label {{
            font-weight: 600;
        }}

        input[type="text"],
        input[type="date"],
        input[type="number"],
        input[type="email"],
        input[type="url"],
        select,
        textarea {{
            width: 100%;
            padding: 10px;
            border: 1px solid #ccd3dd;
            border-radius: 8px;
            font-size: 14px;
            margin-top: 6px;
            margin-bottom: 16px;
            box-sizing: border-box;
        }}

        textarea {{
            min-height: 90px;
        }}

        input[type="checkbox"] {{
            width: auto;
        }}

        .grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 16px;
        }}

        .switches {{
            display: flex;
            gap: 24px;
            margin: 12px 0 24px;
        }}

        .switches label,
        .inline-check {{
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        .field-check-card {{
            display: flex;
            gap: 12px;
            padding: 14px;
            border: 1px solid #dde3ec;
            border-radius: 10px;
            margin-bottom: 10px;
            cursor: pointer;
            background: #fbfcfe;
        }}

        .field-check-card:hover {{
            border-color: #206bc4;
            background: #f4f8ff;
        }}

        .field-card {{
            border: 1px solid #dde3ec;
            background: #fbfcfe;
            padding: 16px;
            border-radius: 10px;
            margin-top: 12px;
        }}

        .field-title {{
            font-weight: 700;
            color: #1f2937;
        }}

        .field-key {{
            color: #667085;
            font-weight: 500;
        }}

        .field-meta,
        .field-help,
        .field-placeholder {{
            color: #667085;
            font-size: 13px;
            margin-top: 4px;
        }}

        .button,
        .btn {{
            background: #206bc4;
            color: white;
            text-decoration: none;
            border: none;
            border-radius: 8px;
            padding: 12px 18px;
            cursor: pointer;
            font-weight: 700;
            display: inline-block;
        }}

        .button {{
            margin-top: 24px;
        }}

        .small {{
            padding: 7px 10px;
            font-size: 13px;
        }}

        .danger {{
            background: #d92d20;
        }}

        .back {{
            display: inline-block;
            margin-bottom: 18px;
            color: #206bc4;
            text-decoration: none;
        }}

        .empty {{
            padding: 16px;
            background: #fff7e6;
            border: 1px solid #ffd591;
            border-radius: 8px;
            color: #8a5a00;
            margin-top: 12px;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
        }}

        th, td {{
            padding: 12px;
            border-bottom: 1px solid #e5e7eb;
            text-align: left;
            vertical-align: top;
        }}

        th {{
            background: #f9fafb;
            font-size: 13px;
            color: #475467;
        }}

        .topbar {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 22px;
        }}

        .actions {{
            white-space: nowrap;
        }}

        .empty-cell {{
            color: #667085;
            text-align: center;
            padding: 24px;
        }}
    </style>
</head>
<body>
<div class="container">
    {body}
</div>
</body>
</html>
"""


def create_project_template_page(field_cards: str) -> str:
    body = f"""
<a class="back" href="/admin/project-templates">← Back to templates</a>

<h1>Create Project Template</h1>
<div class="subtitle">
    Select multiple existing fields here. You do not need to manually create template-field links.
</div>

<form method="post">
    <label>Template Name</label>
    <input type="text" name="name" required>

    <label>Description</label>
    <textarea name="description"></textarea>

    <div class="switches">
        <label>
            <input type="checkbox" name="is_active" checked>
            Active
        </label>

        <label>
            <input type="checkbox" name="is_preset">
            Preset
        </label>
    </div>

    <h2>Fields</h2>

    {field_cards}

    <button class="button" type="submit">Create Template</button>
</form>
"""
    return page_layout("Create Project Template", body)


def manage_project_templates_page(rows: str) -> str:
    body = f"""
<a class="back" href="/admin">← Back to admin</a>

<div class="topbar">
    <h1>Project Templates</h1>
    <a class="btn" href="/admin/create-project-template">Create Template</a>
</div>

<table>
    <thead>
        <tr>
            <th>Name</th>
            <th>Description</th>
            <th>Fields</th>
            <th>Active</th>
            <th>Preset</th>
            <th>Actions</th>
        </tr>
    </thead>
    <tbody>
        {rows}
    </tbody>
</table>
"""
    return page_layout("Manage Project Templates", body, max_width=1200)


def edit_project_template_page(
    template_name: str,
    template_description: str,
    active_checked: str,
    preset_checked: str,
    field_cards: str,
) -> str:
    body = f"""
<a class="back" href="/admin/project-templates">← Back to templates</a>

<h1>Edit Project Template</h1>

<form method="post">
    <label>Template Name</label>
    <input type="text" name="name" value="{html.escape(template_name)}" required>

    <label>Description</label>
    <textarea name="description">{html.escape(template_description or "")}</textarea>

    <div class="switches">
        <label>
            <input type="checkbox" name="is_active" {active_checked}>
            Active
        </label>

        <label>
            <input type="checkbox" name="is_preset" {preset_checked}>
            Preset
        </label>
    </div>

    <h2>Fields</h2>

    {field_cards}

    <button class="button" type="submit">Save Template</button>
</form>
"""
    return page_layout("Edit Project Template", body)


def create_client_project_page(
    user_options: str,
    employee_options: str,
    template_options: str,
    template_field_blocks: str,
) -> str:
    body = f"""
<a class="back" href="/admin">← Back to admin</a>

<h1>Create Client Project</h1>

<form method="post">
    <div class="grid">
        <div>
            <label>Project Name</label>
            <input name="name" required>
        </div>
        <div>
            <label>Slug</label>
            <input name="slug" required>
        </div>
    </div>

    <div class="grid">
        <div>
            <label>Client</label>
            <select name="client_id" required>
                <option value="">Select client</option>
                {user_options}
            </select>
        </div>
        <div>
            <label>Assigned Employee</label>
            <select name="employee_id">
                {employee_options}
            </select>
        </div>
    </div>

    <label>Template</label>
    <select name="template_id" id="template_id">
        {template_options}
    </select>

    <div class="grid">
        <div>
            <label>Start Date</label>
            <input type="date" name="start_date" required>
        </div>
        <div>
            <label>End Date</label>
            <input type="date" name="end_date">
        </div>
    </div>

    <label>Location</label>
    <input name="location">

    <div class="grid">
        <div>
            <label>People Involved Count</label>
            <input type="number" name="people_involved_count" value="1" min="1">
        </div>
        <div>
            <label>Current State</label>
            <input name="current_state" value="planning">
        </div>
    </div>

    <div class="grid">
        <div>
            <label>Total Budget</label>
            <input type="number" step="0.01" name="total_budget" value="0">
        </div>
        <div>
            <label>Amount Paid</label>
            <input type="number" step="0.01" name="amount_paid" value="0">
        </div>
    </div>

    <label class="inline-check">
        <input type="checkbox" name="action_needed_by_user">
        Action needed by user
    </label>

    <h2 style="margin-top: 32px;">Template Fields</h2>

    <div id="no-template-message" class="empty">
        Choose a template to show its fields.
    </div>

    {template_field_blocks}

    <button class="button" type="submit">Create Project</button>
</form>

<script>
function renderTemplateFields() {{
    const selectedTemplateId = document.getElementById("template_id").value;
    const groups = document.querySelectorAll(".template-field-group");
    const emptyMessage = document.getElementById("no-template-message");

    let shown = false;

    groups.forEach(group => {{
        if (group.dataset.templateId === selectedTemplateId) {{
            group.style.display = "block";
            shown = true;
        }} else {{
            group.style.display = "none";
        }}
    }});

    emptyMessage.style.display = shown ? "none" : "block";
}}

document.getElementById("template_id").addEventListener("change", renderTemplateFields);
renderTemplateFields();
</script>
"""
    return page_layout("Create Client Project", body)