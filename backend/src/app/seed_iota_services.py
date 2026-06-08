import os
import json
import uuid
import asyncio
import asyncpg
from datetime import datetime

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@db:5432/iota_db"
)

# asyncpg cannot read SQLAlchemy-style URLs like postgresql+asyncpg://
DATABASE_URL = DATABASE_URL.replace("postgresql+asyncpg://", "postgresql://")


SERVICES_TABLE_CANDIDATES = [
    "iota_services",
    "iotaservices",
    "cms_services",
    "corporate_services",
    "services",
]


SERVICES = [
    {
        "name": "تحول هوشمند سازمانی",
        "slug": "ai-transformation",
        "summary": "طراحی نقشه راه تحول دیجیتال و هوشمندسازی برای سازمان‌ها و صنایع بر پایه داده، فرآیند و هوش مصنوعی.",
        "description": (
            "یوتا با بررسی وضعیت فعلی سازمان، فرآیندهای عملیاتی، زیرساخت داده و نیازهای مدیریتی، مسیر عملیاتی تحول هوشمند را طراحی می‌کند. "
            "خروجی این خدمت شامل شناسایی فرصت‌های هوش مصنوعی، اولویت‌بندی پروژه‌ها، تعریف شاخص‌های موفقیت و برنامه اجرایی قابل پیاده‌سازی است."
        ),
        "icon_identifier": "brain-circuit",
        "sort_order": 1,
        "is_active": True,
        "features": [
            {"title": "ارزیابی بلوغ دیجیتال", "description": "تحلیل وضعیت داده، فرآیند، نرم‌افزارها و آمادگی سازمان برای پیاده‌سازی هوش مصنوعی.", "display_icon": "activity"},
            {"title": "نقشه راه اجرایی", "description": "طراحی برنامه مرحله‌ای برای حرکت از وضعیت فعلی به سازمان داده‌محور و هوشمند.", "display_icon": "route"},
            {"title": "اولویت‌بندی پروژه‌ها", "description": "انتخاب پروژه‌های دارای بیشترین اثر اقتصادی، فنی و عملیاتی برای شروع تحول.", "display_icon": "target"},
        ],
        "content_blocks": [
            {"type": "heading", "title": "تحول هوشمند از کجا شروع می‌شود؟"},
            {"type": "paragraph", "content": "تحول هوشمند تنها نصب چند ابزار نرم‌افزاری نیست؛ بلکه بازطراحی تصمیم‌گیری، جریان داده و فرآیندهای سازمان بر پایه مدل‌های هوش مصنوعی است."},
            {"type": "list", "items": ["تحلیل نیازها و فرآیندهای کلیدی", "شناسایی داده‌های موجود و خلأهای اطلاعاتی", "تعریف پروژه‌های کوتاه‌مدت و بلندمدت هوش مصنوعی"]},
        ],
        "seo_metadata": {
            "title": "تحول هوشمند سازمانی | خدمات یوتا",
            "description": "طراحی نقشه راه تحول دیجیتال و هوشمندسازی سازمان‌ها با هوش مصنوعی، داده و تحلیل فرآیند.",
            "keywords": ["تحول دیجیتال", "تحول هوشمند", "هوش مصنوعی سازمانی", "یوتا"],
        },
    },
    {
        "name": "توسعه نرم‌افزارهای هوش مصنوعی",
        "slug": "ai-software-development",
        "summary": "طراحی و توسعه نرم‌افزارهای اختصاصی مبتنی بر هوش مصنوعی برای اتوماسیون، تصمیم‌سازی و بهینه‌سازی عملیات.",
        "description": (
            "در این خدمت، یوتا سامانه‌های نرم‌افزاری اختصاصی را بر اساس نیاز واقعی سازمان توسعه می‌دهد؛ از پنل‌های مدیریتی و داشبوردهای تحلیلی "
            "تا سامانه‌های پیش‌بینی، توصیه‌گر، کنترل هوشمند و اتوماسیون فرآیند."
        ),
        "icon_identifier": "code-2",
        "sort_order": 2,
        "is_active": True,
        "features": [
            {"title": "طراحی محصول اختصاصی", "description": "تحلیل نیاز، طراحی تجربه کاربری و پیاده‌سازی سامانه متناسب با فرآیند سازمان.", "display_icon": "layout-dashboard"},
            {"title": "اتصال به داده‌های سازمان", "description": "اتصال نرم‌افزار به پایگاه داده، فایل‌ها، APIها و سیستم‌های موجود سازمان.", "display_icon": "database"},
            {"title": "مدل‌های قابل استفاده عملیاتی", "description": "تبدیل مدل‌های هوش مصنوعی به ابزارهای قابل استفاده برای مدیران، کارشناسان و اپراتورها.", "display_icon": "cpu"},
        ],
        "content_blocks": [
            {"type": "heading", "title": "از مدل تا محصول واقعی"},
            {"type": "paragraph", "content": "بسیاری از پروژه‌های هوش مصنوعی در مرحله مدل باقی می‌مانند. تمرکز یوتا تبدیل مدل به نرم‌افزار پایدار، قابل استفاده و قابل توسعه است."},
            {"type": "list", "items": ["پنل مدیریت و داشبورد تحلیلی", "API و بک‌اند مقیاس‌پذیر", "رابط کاربری فارسی و RTL", "استقرار در سرور سازمان یا زیرساخت ابری"]},
        ],
        "seo_metadata": {
            "title": "توسعه نرم‌افزار هوش مصنوعی | خدمات یوتا",
            "description": "طراحی و توسعه نرم‌افزارهای اختصاصی مبتنی بر هوش مصنوعی برای سازمان‌ها و صنایع.",
            "keywords": ["نرم‌افزار هوش مصنوعی", "توسعه نرم‌افزار اختصاصی", "اتوماسیون هوشمند", "یوتا"],
        },
    },
    {
        "name": "تحلیل داده و مدل‌سازی صنعتی",
        "slug": "industrial-data-analysis",
        "summary": "تحلیل داده‌های صنعتی و فرآیندی برای استخراج الگوها، شناسایی پارامترهای اثرگذار و ساخت مدل‌های پیش‌بینی.",
        "description": (
            "یوتا داده‌های خام صنعتی را به بینش قابل استفاده تبدیل می‌کند. این خدمت شامل پاک‌سازی داده، تحلیل آماری، انتخاب ویژگی‌های اثرگذار، "
            "مدل‌سازی یادگیری ماشین و ارائه نتایج قابل فهم برای تیم فنی و مدیریتی است."
        ),
        "icon_identifier": "chart-no-axes-combined",
        "sort_order": 3,
        "is_active": True,
        "features": [
            {"title": "پاک‌سازی و آماده‌سازی داده", "description": "بررسی کیفیت داده، حذف خطاها، مدیریت داده‌های ناقص و آماده‌سازی برای مدل‌سازی.", "display_icon": "filter"},
            {"title": "شناسایی پارامترهای کلیدی", "description": "کاهش تعداد متغیرها و تمرکز روی عوامل موثر بر کیفیت، تولید یا هزینه.", "display_icon": "sliders-horizontal"},
            {"title": "مدل‌سازی پیش‌بینی", "description": "ساخت مدل‌هایی برای پیش‌بینی کیفیت محصول، رفتار فرآیند یا شرایط عملیاتی.", "display_icon": "line-chart"},
        ],
        "content_blocks": [
            {"type": "heading", "title": "داده خام کافی نیست"},
            {"type": "paragraph", "content": "ارزش واقعی داده زمانی ایجاد می‌شود که بتوان از آن برای تصمیم‌گیری، کنترل فرآیند و پیش‌بینی آینده استفاده کرد."},
            {"type": "highlight", "title": "خروجی کلیدی", "content": "تبدیل داده‌های پراکنده و پیچیده صنعتی به شاخص‌ها، مدل‌ها و پیشنهادهای عملیاتی."},
        ],
        "seo_metadata": {
            "title": "تحلیل داده صنعتی | خدمات یوتا",
            "description": "تحلیل داده‌های صنعتی، انتخاب پارامترهای اثرگذار و مدل‌سازی پیش‌بینی با یادگیری ماشین.",
            "keywords": ["تحلیل داده صنعتی", "مدل‌سازی صنعتی", "یادگیری ماشین", "هوش مصنوعی صنعتی"],
        },
    },
    {
        "name": "بهینه‌سازی فرآیندهای صنعتی",
        "slug": "industrial-process-optimization",
        "summary": "بهینه‌سازی پارامترهای تولید، کاهش خطا و افزایش کیفیت محصول با استفاده از داده و مدل‌های هوش مصنوعی.",
        "description": (
            "در صنایع پیچیده، تغییرات کوچک در پارامترهای عملیاتی می‌تواند اثر بزرگی بر کیفیت، مصرف انرژی، نرخ تولید و هزینه داشته باشد. "
            "یوتا با مدل‌سازی فرآیند و تحلیل سناریوها، تنظیمات بهینه و قابل اجرا را پیشنهاد می‌دهد."
        ),
        "icon_identifier": "settings-2",
        "sort_order": 4,
        "is_active": True,
        "features": [
            {"title": "مدل‌سازی فرآیند", "description": "ساخت مدل از رابطه بین پارامترهای عملیاتی و خروجی‌های کلیدی فرآیند.", "display_icon": "workflow"},
            {"title": "پیشنهاد تنظیمات بهینه", "description": "ارائه محدوده‌های مناسب برای متغیرهای قابل کنترل با توجه به هدف تولید.", "display_icon": "gauge"},
            {"title": "کاهش ریسک تصمیم‌گیری", "description": "آزمون سناریوهای مختلف قبل از اعمال تغییرات در خط تولید واقعی.", "display_icon": "shield-check"},
        ],
        "content_blocks": [
            {"type": "heading", "title": "کنترل بهتر با تصمیم‌سازی داده‌محور"},
            {"type": "paragraph", "content": "هدف این خدمت کمک به تیم عملیاتی برای انتخاب تنظیمات بهتر، کاهش آزمون و خطای پرهزینه و حفظ کیفیت محصول است."},
            {"type": "list", "items": ["افزایش پایداری فرآیند", "بهبود کیفیت خروجی", "کاهش مصرف انرژی یا مواد", "کمک به اپراتور در تصمیم‌گیری"]},
        ],
        "seo_metadata": {
            "title": "بهینه‌سازی فرآیند صنعتی | خدمات یوتا",
            "description": "بهینه‌سازی فرآیندهای تولید و کنترل پارامترهای صنعتی با هوش مصنوعی و تحلیل داده.",
            "keywords": ["بهینه‌سازی فرآیند", "هوش مصنوعی صنعتی", "کنترل فرآیند", "یادگیری ماشین"],
        },
    },
    {
        "name": "بینایی ماشین و پردازش تصویر",
        "slug": "computer-vision",
        "summary": "پیاده‌سازی سامانه‌های بینایی ماشین برای کنترل کیفیت، تشخیص عیب، پایش تصویری و استخراج اطلاعات از تصاویر و ویدئوها.",
        "description": (
            "یوتا از مدل‌های بینایی ماشین برای تحلیل تصویر و ویدئو در کاربردهایی مانند کنترل کیفیت، تشخیص نقص، شمارش، طبقه‌بندی و پایش ایمنی استفاده می‌کند. "
            "این سامانه‌ها می‌توانند با دوربین‌ها، خطوط تولید و نرم‌افزارهای موجود یکپارچه شوند."
        ),
        "icon_identifier": "scan-eye",
        "sort_order": 5,
        "is_active": True,
        "features": [
            {"title": "تشخیص عیب", "description": "شناسایی خطاها، ترک‌ها، ناهماهنگی‌ها یا نقص‌های ظاهری در محصول.", "display_icon": "search-check"},
            {"title": "کنترل کیفیت تصویری", "description": "ارزیابی خودکار کیفیت خروجی با استفاده از تصویر یا ویدئو.", "display_icon": "badge-check"},
            {"title": "یکپارچه‌سازی عملیاتی", "description": "اتصال مدل بینایی ماشین به دوربین، داشبورد یا سیستم هشدار سازمان.", "display_icon": "cable"},
        ],
        "content_blocks": [
            {"type": "heading", "title": "دیدن، تحلیل کردن، تصمیم گرفتن"},
            {"type": "paragraph", "content": "بینایی ماشین امکان می‌دهد بخشی از پایش بصری و کنترل کیفیت که وابسته به نیروی انسانی است، به شکل پایدار و سریع انجام شود."},
            {"type": "highlight", "title": "کاربردها", "content": "کنترل کیفیت، پایش خط تولید، تشخیص عیب، شمارش محصول، تحلیل ویدئوی صنعتی."},
        ],
        "seo_metadata": {
            "title": "بینایی ماشین و پردازش تصویر | خدمات یوتا",
            "description": "سامانه‌های بینایی ماشین برای کنترل کیفیت، تشخیص عیب و تحلیل تصویر در صنعت.",
            "keywords": ["بینایی ماشین", "پردازش تصویر", "کنترل کیفیت", "تشخیص عیب", "هوش مصنوعی"],
        },
    },
    {
        "name": "پایش هوشمند و نگهداری پیش‌بینانه",
        "slug": "predictive-maintenance",
        "summary": "پایش وضعیت تجهیزات و پیش‌بینی خرابی‌ها برای کاهش توقف تولید، هزینه تعمیرات و ریسک‌های عملیاتی.",
        "description": (
            "در این خدمت، داده‌های تجهیزات، سنسورها، سوابق تعمیرات و شرایط عملیاتی تحلیل می‌شوند تا نشانه‌های اولیه خرابی، افت عملکرد یا نیاز به سرویس شناسایی شود. "
            "خروجی می‌تواند به شکل داشبورد، هشدار یا گزارش تصمیم‌یار در اختیار تیم نگهداری قرار گیرد."
        ),
        "icon_identifier": "wrench",
        "sort_order": 6,
        "is_active": True,
        "features": [
            {"title": "تشخیص الگوهای خرابی", "description": "تحلیل داده‌های تاریخی برای کشف نشانه‌های منتهی به خرابی یا افت عملکرد.", "display_icon": "alert-triangle"},
            {"title": "هشدار زودهنگام", "description": "ارائه هشدار قبل از وقوع توقف یا خرابی جدی در تجهیزات کلیدی.", "display_icon": "bell-ring"},
            {"title": "کاهش توقف تولید", "description": "کمک به برنامه‌ریزی بهتر تعمیرات و کاهش توقف‌های ناگهانی.", "display_icon": "timer-reset"},
        ],
        "content_blocks": [
            {"type": "heading", "title": "از تعمیر واکنشی به نگهداری پیش‌بینانه"},
            {"type": "paragraph", "content": "با تحلیل داده‌های تجهیز و فرآیند می‌توان قبل از بروز خرابی جدی، ریسک را تشخیص داد و برای آن اقدام کرد."},
            {"type": "list", "items": ["کاهش توقف ناگهانی", "بهبود برنامه‌ریزی تعمیرات", "کاهش هزینه نگهداری", "افزایش قابلیت اطمینان تجهیزات"]},
        ],
        "seo_metadata": {
            "title": "نگهداری پیش‌بینانه | خدمات یوتا",
            "description": "پایش هوشمند تجهیزات و پیش‌بینی خرابی با هوش مصنوعی برای کاهش توقف تولید.",
            "keywords": ["نگهداری پیش‌بینانه", "پایش هوشمند", "خرابی تجهیزات", "هوش مصنوعی صنعتی"],
        },
    },
]


async def find_services_table(conn):
    rows = await conn.fetch(
        """
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'public'
        """
    )
    existing = {row["table_name"] for row in rows}

    for name in SERVICES_TABLE_CANDIDATES:
        if name in existing:
            return name

    raise RuntimeError(
        f"Could not find services table. Existing tables: {sorted(existing)}"
    )


async def get_columns(conn, table_name):
    rows = await conn.fetch(
        """
        SELECT column_name
        FROM information_schema.columns
        WHERE table_schema = 'public'
          AND table_name = $1
        """,
        table_name,
    )
    return {row["column_name"] for row in rows}


def json_for_db(value):
    return json.dumps(value, ensure_ascii=False)


async def seed():
    conn = await asyncpg.connect(DATABASE_URL)

    try:
        table_name = await find_services_table(conn)
        columns = await get_columns(conn, table_name)

        print(f"Using table: {table_name}")
        print(f"Detected columns: {sorted(columns)}")

        for service in SERVICES:
            service_id = str(uuid.uuid4())
            now = datetime.now()
            seo = service.get("seo_metadata") or {}

            row = {
                "id": service_id,
                "name": service["name"],
                "title": service["name"],  # inserted only if your table uses title instead of name
                "slug": service["slug"],
                "summary": service["summary"],
                "description": service["description"],
                "icon_identifier": service.get("icon_identifier"),
                "features": json_for_db(service.get("features", [])),
                "content_blocks": json_for_db(service.get("content_blocks", [])),
                "seo_metadata": json_for_db({
                    "meta_title": seo.get("title"),
                    "meta_description": seo.get("description"),
                    "meta_keywords": seo.get("keywords"),
                }),
                "seo_title": seo.get("title"),
                "seo_description": seo.get("description"),
                "seo_keywords": json_for_db(seo.get("keywords", [])),
                "is_active": service.get("is_active", True),
                "sort_order": True,
                "cover_image_id": None,
                "created_at": now,
                "updated_at": now,
            }

            # Only insert columns that actually exist in your DB
            insert_data = {
                key: value
                for key, value in row.items()
                if key in columns
            }

            col_names = list(insert_data.keys())
            placeholders = [f"${i}" for i in range(1, len(col_names) + 1)]
            values = [insert_data[col] for col in col_names]

            update_cols = [
                col for col in col_names
                if col not in {"id", "slug", "created_at"}
            ]

            update_sql = ", ".join(
                f"{col} = EXCLUDED.{col}"
                for col in update_cols
            )

            sql = f"""
                INSERT INTO {table_name} ({", ".join(col_names)})
                VALUES ({", ".join(placeholders)})
                ON CONFLICT (slug)
                DO UPDATE SET
                    {update_sql}
            """

            await conn.execute(sql, *values)
            print(f"Seeded: {service['name']}")

        print("Done. Services inserted/updated successfully.")

    finally:
        await conn.close()


if __name__ == "__main__":
    asyncio.run(seed())
