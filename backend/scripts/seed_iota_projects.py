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


PROJECTS_TABLE_CANDIDATES = [
    "iota_projects",
    "iotaprojects",
    "portfolio_projects",
    "projects",
]


PROJECTS = [
    {
        "title": "تحلیل داده‌ی فرآیند آهن اسفنجی",
        "slug": "sponge-iron-process-data-analysis",
        "description": (
            "یکی از مراحل پیاده‌سازی مدل‌های هوش مصنوعی برای یک فرآیند، تحلیل داده‌های فرآیندی "
            "و استخراج اطلاعات مفید از این داده‌ها است. در طرح هوشمندسازی واحد احیای مستقیم فولاد "
            "به دلیل تعداد کم و اعتبار پایین داده‌ها، تحلیل داده از اهمیت بالایی برخوردار است."
        ),
        "challenge": (
            "فرآیند احیای مستقیم آهن دارای بیش از 1000 پارامتر موثر درگیر است که پایش و کنترل "
            "پیوسته‌ی آن‌ها برای اپراتور انسانی بسیار دشوار و در عمل غیر ممکن است. افزون براین "
            "به دلیل تجربه محدود، برخی از پارامترهای موثر نادیده گرفته می‌شوند."
        ),
        "solution": (
            "در این طرح، با تحلیل تخصصی داده‌های فرآیندی یکساله، 1000 پارامتر درگیر به حدود "
            "50 پارامتر با بیشترین اثرگذاری کاهش داده‌شد."
        ),
        "results": (
            "اهمیت بالای برخی از این پارامترها از پیش شناخته‌‌شده و برخی دیگر نیز با تحلیل "
            "آماری و فنی افزوده شدند که به افزایش کنترل و درک اپراتور از فرآیند کمک شایانی کرد."
        ),
        "location": "ایران",
        "completion_date": None,
        "client_name": None,
        "is_featured": True,
        "is_published": True,
        "content_blocks": [
            {
                "type": "paragraph",
                "content": "یکی از مراحل پیاده‌سازی مدل‌های هوش مصنوعی برای یک فرآیند، تحلیل داده‌های فرآیندی و استخراج اطلاعات مفید از این داده‌ها است."
            },
            {
                "type": "paragraph",
                "content": "در طرح هوشمندسازی واحد احیای مستقیم فولاد به دلیل تعداد کم و اعتبار پایین داده‌ها، تحلیل داده از اهمیت بالایی برخوردار است."
            },
            {
                "type": "paragraph",
                "content": "فرآیند احیای مستقیم آهن دارای بیش از 1000 پارامتر موثر درگیر است که پایش و کنترل پیوسته‌ی آن‌ها برای اپراتور انسانی بسیار دشوار و در عمل غیر ممکن است."
            },
            {
                "type": "highlight",
                "title": "نتیجه کلیدی",
                "content": "کاهش بیش از 1000 پارامتر فرآیندی به حدود 50 پارامتر اثرگذار."
            },
        ],
        "seo_metadata": {
            "title": "تحلیل داده‌ی فرآیند آهن اسفنجی | پروژه یوتا",
            "description": "تحلیل داده‌های فرآیندی واحد احیای مستقیم فولاد و کاهش پارامترهای موثر با هوش مصنوعی.",
            "keywords": [
                "تحلیل داده صنعتی",
                "آهن اسفنجی",
                "احیای مستقیم",
                "هوش مصنوعی در فولاد",
                "یوتا"
            ],
        },
    },
    {
        "title": "بهینه‌سازی فرآیند احیای مستقیم",
        "slug": "direct-reduction-process-optimization",
        "description": (
            "فرآیند احیاء مستقیم MIDREX بر مبنای یک کوره احیاء بستر متحرک با فشار کم است "
            "که در آن گاز احیایی یا گاز سنتز در جهت معکوس به سمت سنگ اکسید آهن یا گندله‌های "
            "اکسید آهن در بستر حرکت می‌کند."
        ),
        "challenge": (
            "تولید آهن اسفنجی با چالش‌هایی مانند تأثیرپذیری درصد متالیزاسیون نهایی آهن از "
            "پارامترهای فرآیند، مشخصات گندله، افت فشار، فرسودگی کاتالیست‌ها و تغییر مشخصات "
            "گندله ورودی روبه‌رو است."
        ),
        "solution": (
            "با تحلیل اطلاعات چندین ساله و استفاده از مدل‌های یادگیری ماشین، متغیرهای قابل "
            "کنترل فرآیند برای حفظ کیفیت محصول و بهبود درصد متالیزاسیون بررسی و تنظیم شدند."
        ),
        "results": (
            "در این طرح از یادگیری ماشین برای پیش‌بینی کیفیت محصول خروجی با دقت بالاتر از 99% "
            "و کمک به کنترل فرآیند استفاده شد و نتیجه به صورت یک نرم‌افزار با رابط کاربری آسان "
            "در اختیار اپراتور قرار گرفت."
        ),
        "location": "ایران",
        "completion_date": None,
        "client_name": None,
        "is_featured": True,
        "is_published": True,
        "content_blocks": [
            {
                "type": "paragraph",
                "content": "فرآیند احیاء مستقیم MIDREX بر مبنای یک کوره احیاء بستر متحرک با فشار کم است."
            },
            {
                "type": "paragraph",
                "content": "از مهم‌ترین چالش‌ها، تأثیرپذیری درصد متالیزاسیون نهایی آهن از پارامترهای فرآیند و مشخصات گندله است."
            },
            {
                "type": "paragraph",
                "content": "با تحلیل اطلاعات چندین ساله، متغیرهای قابل کنترل به صورتی تنظیم شدند که در عین افزایش نرخ تولید، درصد متالیزاسیون در بازه مطلوب باقی بماند."
            },
            {
                "type": "highlight",
                "title": "دقت مدل",
                "content": "پیش‌بینی کیفیت محصول خروجی با دقت بالاتر از 99%."
            },
        ],
        "seo_metadata": {
            "title": "بهینه‌سازی فرآیند احیای مستقیم | پروژه یوتا",
            "description": "پیش‌بینی کیفیت محصول آهن اسفنجی و بهینه‌سازی فرآیند احیای مستقیم با یادگیری ماشین.",
            "keywords": [
                "بهینه‌سازی فرآیند",
                "احیای مستقیم",
                "MIDREX",
                "یادگیری ماشین",
                "هوش مصنوعی صنعتی"
            ],
        },
    },
    {
        "title": "صنعتی‌سازی تولید نانوسیلیکا",
        "slug": "industrial-nanosilica-production",
        "description": (
            "نانوسیلیکا یکی از پرکاربردترین نانوپودرهای صنعتی است که به عنوان پرکننده و "
            "استحکام‌بخش در بسیاری از صنایع از جمله سیمان و لاستیک و تایر استفاده می‌گردد."
        ),
        "challenge": (
            "توسعه دانش فنی تولید پودر نانوسیلیکای صنعتی به روش رسوبی نیازمند کنترل دقیق "
            "پارامترهای فرآیندی و اعتبارسنجی کیفیت محصول نهایی در مقایسه با نمونه خارجی بود."
        ),
        "solution": (
            "در این طرح، داده‌های مورد نیاز از منابع مختلف و آزمایش‌های عملی جمع‌آوری شدند و "
            "مدل‌های یادگیری ماشین برای بهینه‌سازی پارامترهای فرآیند تولید به کار گرفته شدند."
        ),
        "results": (
            "پودر تولیدی نانوسیلیکا در نهایت در مقایسه با نمونه خارجی مورد تایید قرار گرفت."
        ),
        "location": "ایران",
        "completion_date": None,
        "client_name": "شرکت صنایع معدنی",
        "is_featured": True,
        "is_published": True,
        "content_blocks": [
            {
                "type": "paragraph",
                "content": "نانوسیلیکا یکی از پرکاربردترین نانوپودرهای صنعتی است و در صنایعی مانند سیمان، لاستیک و تایر استفاده می‌شود."
            },
            {
                "type": "paragraph",
                "content": "در این طرح، دانش فنی تولید پودر نانوسیلیکای صنعتی به روش رسوبی برای شرکت صنایع معدنی توسعه داده شد."
            },
            {
                "type": "paragraph",
                "content": "مدل‌های یادگیری ماشین برای بهینه‌سازی پارامترهای فرآیند تولید استفاده شدند."
            },
            {
                "type": "highlight",
                "title": "خروجی پروژه",
                "content": "تایید پودر تولیدی در مقایسه با نمونه خارجی."
            },
        ],
        "seo_metadata": {
            "title": "صنعتی‌سازی تولید نانوسیلیکا | پروژه یوتا",
            "description": "توسعه دانش فنی تولید نانوسیلیکا و بهینه‌سازی پارامترهای تولید با یادگیری ماشین.",
            "keywords": [
                "نانوسیلیکا",
                "نانوپودر صنعتی",
                "یادگیری ماشین",
                "بهینه‌سازی تولید",
                "یوتا"
            ],
        },
    },
    {
        "title": "توسعه کاتالیست پایه آلومینا",
        "slug": "alumina-based-catalyst-development",
        "description": (
            "کاتالیست پایه آلومینا برای تولید اتیلن استفاده می‌شود و از جمله موادی است که "
            "به عنوان کاتالیست در صنعت نفت و تصفیه مواد نفتی کاربرد دارد."
        ),
        "challenge": (
            "یکی از مهم‌ترین ویژگی‌های مؤثر در کیفیت عملکرد این کاتالیست، سطح ویژه پایه و "
            "درصد انتخاب‌پذیری کاتالیست است که میزان پیشروی و احتمال انجام واکنش را تعیین می‌کند."
        ),
        "solution": (
            "در این طرح از یادگیری ماشین برای بهینه‌سازی پارامترهای مؤثر بر سطح ویژه و "
            "دستیابی به سطح ویژه بهینه استفاده شد."
        ),
        "results": (
            "مدل یادگیری ماشین روی نمونه‌های پیشین آموزش داده شد، مقدار پارامترهای مناسب "
            "برای دستیابی به سطح ویژه مناسب به دست آمد و در نهایت تحلیل مدل با آزمون‌های عملی "
            "سنجیده و پروتکل تولید محصول نهایی شد."
        ),
        "location": "ایران",
        "completion_date": None,
        "client_name": None,
        "is_featured": False,
        "is_published": True,
        "content_blocks": [
            {
                "type": "paragraph",
                "content": "کاتالیست پایه آلومینا برای تولید اتیلن استفاده می‌شود و در صنعت نفت و تصفیه مواد نفتی کاربرد دارد."
            },
            {
                "type": "paragraph",
                "content": "سطح ویژه پایه و درصد انتخاب‌پذیری کاتالیست از عوامل مهم در کیفیت عملکرد این ماده هستند."
            },
            {
                "type": "paragraph",
                "content": "یادگیری ماشین برای بهینه‌سازی پارامترهای مؤثر بر سطح ویژه و دستیابی به سطح ویژه بهینه استفاده شد."
            },
            {
                "type": "highlight",
                "title": "اعتبارسنجی",
                "content": "تحلیل مدل با آزمون‌های عملی سنجیده و پروتکل تولید محصول نهایی شد."
            },
        ],
        "seo_metadata": {
            "title": "توسعه کاتالیست پایه آلومینا | پروژه یوتا",
            "description": "بهینه‌سازی سطح ویژه کاتالیست پایه آلومینا با یادگیری ماشین و آزمون عملی.",
            "keywords": [
                "کاتالیست آلومینا",
                "تولید اتیلن",
                "یادگیری ماشین",
                "صنعت نفت",
                "بهینه‌سازی کاتالیست"
            ],
        },
    },
    {
        "title": "توسعه کاتالیست بر پایه خاک رس",
        "slug": "clay-based-catalyst-development",
        "description": (
            "رس فعال که از فعال‌سازی خاک رس معدنی به کمک اسید به دست می‌آید، از جمله موادی "
            "است که به عنوان کاتالیست در صنعت نفت و تصفیه مواد نفتی استفاده می‌گردد."
        ),
        "challenge": (
            "یکی از مهم‌ترین ویژگی‌های مؤثر در کیفیت عملکرد رس فعال، سطح ویژه آن است که "
            "میزان تماس مواد با سطح کاتالیست و احتمال انجام واکنش را تعیین می‌کند."
        ),
        "solution": (
            "در این طرح از یادگیری ماشین برای بهینه‌سازی پارامترهای مؤثر بر سطح ویژه و "
            "دستیابی به سطح ویژه بالاتر استفاده شد."
        ),
        "results": (
            "مدل یادگیری ماشین از روی نمونه‌های پیشین آموزش داده شد، مقدار پارامترهای مناسب "
            "برای دستیابی به سطح ویژه بالاتر به دست آمد و در نهایت تحلیل مدل با آزمون‌های عملی "
            "سنجیده و پروتکل تولید محصول نهایی شد."
        ),
        "location": "ایران",
        "completion_date": None,
        "client_name": None,
        "is_featured": False,
        "is_published": True,
        "content_blocks": [
            {
                "type": "paragraph",
                "content": "رس فعال از فعال‌سازی خاک رس معدنی به کمک اسید به دست می‌آید و در صنعت نفت و تصفیه مواد نفتی کاربرد دارد."
            },
            {
                "type": "paragraph",
                "content": "سطح ویژه رس فعال از ویژگی‌های مهم در کیفیت عملکرد آن است."
            },
            {
                "type": "paragraph",
                "content": "مدل یادگیری ماشین برای بهینه‌سازی پارامترهای مؤثر بر سطح ویژه و دستیابی به سطح ویژه بالاتر استفاده شد."
            },
            {
                "type": "highlight",
                "title": "خروجی پروژه",
                "content": "نهایی‌سازی پروتکل تولید محصول پس از سنجش مدل با آزمون‌های عملی."
            },
        ],
        "seo_metadata": {
            "title": "توسعه کاتالیست بر پایه خاک رس | پروژه یوتا",
            "description": "بهینه‌سازی پارامترهای تولید رس فعال و افزایش سطح ویژه با یادگیری ماشین.",
            "keywords": [
                "کاتالیست خاک رس",
                "رس فعال",
                "یادگیری ماشین",
                "صنعت نفت",
                "بهینه‌سازی فرآیند"
            ],
        },
    },
]


async def find_projects_table(conn):
    rows = await conn.fetch(
        """
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'public'
        """
    )
    existing = {row["table_name"] for row in rows}

    for name in PROJECTS_TABLE_CANDIDATES:
        if name in existing:
            return name

    raise RuntimeError(
        f"Could not find projects table. Existing tables: {sorted(existing)}"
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


async def seed():
    conn = await asyncpg.connect(DATABASE_URL)

    try:
        table_name = await find_projects_table(conn)
        columns = await get_columns(conn, table_name)

        print(f"Using table: {table_name}")
        print(f"Detected columns: {sorted(columns)}")

        for project in PROJECTS:
            project_id = str(uuid.uuid4())

            now = datetime.now()

            seo = project.get("seo_metadata") or {}

            row = {
                "id": project_id,
                "title": project["title"],
                "slug": project["slug"],
                "description": project["description"],

                # These only insert if your DB table has these columns
                "challenge": project.get("challenge"),
                "solution": project.get("solution"),
                "results": project.get("results"),
                "location": project.get("location"),
                "completion_date": project.get("completion_date"),
                "client_name": project.get("client_name"),

                "is_featured": project["is_featured"],
                "is_published": project["is_published"],
                "content_blocks": json.dumps(project["content_blocks"], ensure_ascii=False),
                "cover_image_id": None,

                # Your real table has these, not seo_metadata
                "seo_title": seo.get("title"),
                "seo_description": seo.get("description"),

                # Your DB requires these and has no automatic default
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
            print(f"Seeded: {project['title']}")

        print("Done. Projects inserted/updated successfully.")

    finally:
        await conn.close()


if __name__ == "__main__":
    asyncio.run(seed())