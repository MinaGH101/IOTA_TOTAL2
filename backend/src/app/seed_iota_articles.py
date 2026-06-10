import os
import requests
from datetime import datetime

API_BASE_URL = os.getenv("API_BASE_URL", "http://backend:8000/api/v1")
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "admin@iota.com")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "123456")


def now_naive_iso():
    # DB columns are TIMESTAMP WITHOUT TIME ZONE, so do not send timezone-aware values.
    return datetime.now().replace(microsecond=0).isoformat()

ARTICLES = [
    {
        "title": "نقش هوش مصنوعی در کاهش توقف تولید صنعتی",
        "slug": "industrial-ai-downtime-reduction",
        "summary": "بررسی کاربرد مدل‌های هوش مصنوعی در پایش تجهیزات، پیش‌بینی خرابی و کاهش توقف‌های ناگهانی تولید.",
        "category": "هوش مصنوعی صنعتی",
        "content_blocks": [
            {
                "type": "paragraph",
                "content": "در صنایع فرایندی، توقف ناگهانی تجهیزات یکی از مهم‌ترین عوامل افزایش هزینه، کاهش بهره‌وری و اختلال در برنامه تولید است. بسیاری از این توقف‌ها پیش از وقوع، نشانه‌هایی در داده‌های عملیاتی، دما، فشار، ارتعاش، جریان و کیفیت محصول نشان می‌دهند. چالش اصلی این است که این نشانه‌ها معمولا در حجم زیادی از داده‌ها پنهان می‌شوند و تشخیص آن‌ها برای اپراتور انسانی دشوار است."
            },
            {
                "type": "image",
                "src": "/static/uploads/article-industrial-ai-downtime-01.jpg",
                "alt": "پایش تجهیزات صنعتی با هوش مصنوعی",
                "caption": "تحلیل داده‌های صنعتی برای شناسایی الگوهای غیرعادی پیش از توقف تولید"
            },
            {
                "type": "paragraph",
                "content": "هوش مصنوعی با تحلیل پیوسته داده‌های تاریخی و لحظه‌ای می‌تواند رفتار طبیعی تجهیزات را یاد بگیرد و انحراف‌های کوچک اما معنادار را شناسایی کند. این مدل‌ها به جای واکنش پس از خرابی، امکان اقدام پیشگیرانه را فراهم می‌کنند و به تیم‌های نگهداری و بهره‌برداری کمک می‌کنند تا تصمیم‌ها را بر اساس داده و احتمال وقوع خرابی اتخاذ کنند."
            },
            {
                "type": "image",
                "src": "/static/uploads/article-industrial-ai-downtime-02.jpg",
                "alt": "داشبورد پایش وضعیت تجهیزات",
                "caption": "داشبوردهای هوشمند می‌توانند هشدارهای قابل اقدام برای اپراتورها تولید کنند"
            },
            {
                "type": "paragraph",
                "content": "مزیت اصلی این رویکرد، کاهش هزینه‌های تعمیرات اضطراری، افزایش قابلیت اطمینان خطوط تولید و بهبود برنامه‌ریزی توقف‌های تعمیراتی است. زمانی که مدل‌ها با دانش فرایندی ترکیب شوند، خروجی آن‌ها برای اپراتور قابل اعتمادتر و کاربردی‌تر می‌شود و سازمان می‌تواند از پایش سنتی به سمت نگهداری پیش‌بینانه حرکت کند."
            },
            {
                "type": "highlight",
                "title": "نتیجه کلیدی",
                "content": "پایش هوشمند تجهیزات می‌تواند توقف‌های ناگهانی را کاهش دهد و تصمیم‌گیری تیم بهره‌برداری را داده‌محور کند."
            }
        ],
        "seo_metadata": {
            "meta_title": "هوش مصنوعی و کاهش توقف تولید صنعتی",
            "meta_description": "کاربرد هوش مصنوعی در پایش تجهیزات، نگهداری پیش‌بینانه و کاهش توقف‌های ناگهانی تولید.",
            "meta_keywords": ["هوش مصنوعی صنعتی", "نگهداری پیش‌بینانه", "کاهش توقف تولید", "پایش تجهیزات"]
        },
        "tags": ["هوش مصنوعی", "صنعت", "نگهداری پیش‌بینانه", "تحلیل داده"],
        "status": "published",
        "is_published": True,
        "published_at": now_naive_iso(),
        "cover_image_id": None
    },
    {
        "title": "چرا تحلیل داده پیش از مدل‌سازی صنعتی اهمیت دارد؟",
        "slug": "industrial-data-analysis-before-modeling",
        "summary": "تحلیل داده‌های خام صنعتی پیش‌نیاز ساخت مدل‌های دقیق، قابل اعتماد و قابل استفاده در محیط واقعی تولید است.",
        "category": "تحلیل داده صنعتی",
        "content_blocks": [
            {
                "type": "paragraph",
                "content": "بسیاری از پروژه‌های هوش مصنوعی صنعتی با این تصور آغاز می‌شوند که مدل‌سازی اولین گام اصلی است، اما در عمل کیفیت مدل تا حد زیادی به کیفیت داده و فهم فرایند وابسته است. داده‌های صنعتی معمولا شامل نویز، مقادیر گمشده، خطاهای سنسوری، تغییر شرایط بهره‌برداری و دوره‌های غیرعادی هستند که بدون تحلیل دقیق می‌توانند مدل را گمراه کنند."
            },
            {
                "type": "image",
                "src": "/static/uploads/article-industrial-data-analysis-01.jpg",
                "alt": "تحلیل داده‌های فرایندی صنعتی",
                "caption": "آماده‌سازی و پاک‌سازی داده‌ها پایه مدل‌سازی قابل اعتماد است"
            },
            {
                "type": "paragraph",
                "content": "تحلیل داده به تیم فنی کمک می‌کند تا متغیرهای اثرگذار را از میان صدها یا هزاران پارامتر شناسایی کند. این مرحله فقط یک کار آماری نیست، بلکه نیازمند ترکیب دانش مهندسی فرایند با روش‌های تحلیلی است. زمانی که داده‌ها در بستر فرایند تفسیر شوند، می‌توان روابط واقعی را از همبستگی‌های تصادفی جدا کرد."
            },
            {
                "type": "image",
                "src": "/static/uploads/article-industrial-data-analysis-02.jpg",
                "alt": "انتخاب ویژگی‌های مهم در داده صنعتی",
                "caption": "انتخاب متغیرهای موثر باعث ساده‌تر و دقیق‌تر شدن مدل می‌شود"
            },
            {
                "type": "paragraph",
                "content": "نتیجه تحلیل داده خوب، مدلی است که نه تنها روی داده‌های گذشته عملکرد خوبی دارد، بلکه در شرایط واقعی تولید نیز قابل اتکا است. این مرحله ریسک پروژه را کاهش می‌دهد، مسیر توسعه مدل را کوتاه‌تر می‌کند و باعث می‌شود خروجی نهایی برای اپراتور و مدیر تولید قابل فهم و قابل استفاده باشد."
            },
            {
                "type": "highlight",
                "title": "پیام اصلی",
                "content": "بدون تحلیل داده و شناخت فرایند، حتی پیشرفته‌ترین مدل‌های هوش مصنوعی نیز ممکن است خروجی غیرقابل اعتماد تولید کنند."
            }
        ],
        "seo_metadata": {
            "meta_title": "اهمیت تحلیل داده در مدل‌سازی صنعتی",
            "meta_description": "چرا تحلیل داده‌های صنعتی پیش از ساخت مدل هوش مصنوعی برای دقت و اعتمادپذیری ضروری است.",
            "meta_keywords": ["تحلیل داده صنعتی", "مدل‌سازی صنعتی", "هوش مصنوعی", "انتخاب ویژگی"]
        },
        "tags": ["تحلیل داده", "مدل‌سازی", "هوش مصنوعی صنعتی", "داده فرایندی"],
        "status": "published",
        "is_published": True,
        "published_at": now_naive_iso(),
        "cover_image_id": None
    },
    {
        "title": "از داشبورد تا تصمیم‌یار؛ مسیر بلوغ سامانه‌های صنعتی هوشمند",
        "slug": "industrial-dashboard-to-decision-support",
        "summary": "سامانه‌های هوشمند صنعتی زمانی ارزش واقعی ایجاد می‌کنند که از نمایش داده فراتر رفته و به تصمیم‌یار عملیاتی تبدیل شوند.",
        "category": "تحول دیجیتال صنعتی",
        "content_blocks": [
            {
                "type": "paragraph",
                "content": "داشبوردهای صنعتی در بسیاری از سازمان‌ها اولین گام برای دیجیتالی‌سازی بهره‌برداری هستند. این داشبوردها داده‌ها را قابل مشاهده می‌کنند، اما نمایش داده به تنهایی لزوما منجر به تصمیم بهتر نمی‌شود. زمانی ارزش واقعی ایجاد می‌شود که سامانه بتواند وضعیت را تحلیل کند، ریسک‌ها را تشخیص دهد و اقدام پیشنهادی ارائه دهد."
            },
            {
                "type": "image",
                "src": "/static/uploads/article-dashboard-decision-support-01.jpg",
                "alt": "داشبورد صنعتی هوشمند",
                "caption": "داشبوردها نقطه شروع خوبی هستند، اما تصمیم‌یارها ارزش عملیاتی بیشتری ایجاد می‌کنند"
            },
            {
                "type": "paragraph",
                "content": "در مرحله تصمیم‌یار، سامانه فقط شاخص‌ها را نمایش نمی‌دهد، بلکه رفتار آینده فرایند را پیش‌بینی کرده و پیامدهای احتمالی تصمیم‌ها را نشان می‌دهد. برای مثال، می‌تواند هشدار دهد که ادامه وضعیت فعلی باعث افت کیفیت محصول می‌شود یا تغییر یک پارامتر کنترلی می‌تواند مصرف انرژی را کاهش دهد."
            },
            {
                "type": "image",
                "src": "/static/uploads/article-dashboard-decision-support-02.jpg",
                "alt": "تصمیم‌یار صنعتی مبتنی بر داده",
                "caption": "تصمیم‌یار صنعتی باید خروجی قابل اقدام و قابل فهم برای کاربر تولید کند"
            },
            {
                "type": "paragraph",
                "content": "بلوغ سامانه‌های صنعتی هوشمند به کیفیت داده، اتصال به سیستم‌های موجود، فهم نیاز کاربر و طراحی تجربه کاربری وابسته است. اگر خروجی مدل برای اپراتور قابل فهم نباشد یا با منطق فرایند همخوانی نداشته باشد، حتی مدل دقیق نیز در عمل استفاده نخواهد شد. بنابراین طراحی سامانه باید از ابتدا با نگاه عملیاتی انجام شود."
            },
            {
                "type": "highlight",
                "title": "بلوغ دیجیتال",
                "content": "هدف نهایی، ساخت ابزارهایی است که به تصمیم‌گیری بهتر، سریع‌تر و قابل اعتمادتر در محیط صنعتی کمک کنند."
            }
        ],
        "seo_metadata": {
            "meta_title": "از داشبورد صنعتی تا تصمیم‌یار هوشمند",
            "meta_description": "مسیر بلوغ سامانه‌های صنعتی هوشمند از نمایش داده تا تصمیم‌یار عملیاتی مبتنی بر هوش مصنوعی.",
            "meta_keywords": ["داشبورد صنعتی", "تصمیم‌یار", "تحول دیجیتال", "هوش مصنوعی صنعتی"]
        },
        "tags": ["داشبورد", "تصمیم‌یار", "تحول دیجیتال", "صنعت هوشمند"],
        "status": "published",
        "is_published": True,
        "published_at": now_naive_iso(),
        "cover_image_id": None
    }
]


def login() -> str:
    url = f"{API_BASE_URL}/auth/login"
    response = requests.post(
        url,
        data={"username": ADMIN_EMAIL, "password": ADMIN_PASSWORD},
        timeout=30,
    )
    response.raise_for_status()
    data = response.json()
    token = data.get("access_token")
    if not token:
        raise RuntimeError(f"Login response did not include access_token: {data}")
    return token


def create_article(token: str, article: dict) -> None:
    url = f"{API_BASE_URL}/cms/articles"
    response = requests.post(
        url,
        json=article,
        headers={"Authorization": f"Bearer {token}"},
        timeout=30,
    )

    if response.status_code == 400 and "slug" in response.text.lower():
        print(f"Skipped existing article: {article['title']}")
        return

    if response.status_code >= 400:
        print(f"Failed article: {article['title']}")
        print(response.status_code, response.text)
        response.raise_for_status()

    print(f"Created article: {article['title']}")


def main():
    token = login()
    for article in ARTICLES:
        create_article(token, article)
    print("Done. Articles seeded successfully.")


if __name__ == "__main__":
    main()
