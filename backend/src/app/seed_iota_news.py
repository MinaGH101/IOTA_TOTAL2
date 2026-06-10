import os
import requests
from datetime import datetime

API_BASE_URL = os.getenv("API_BASE_URL", "http://backend:8000/api/v1")
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "admin@iota.com")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "123456")


def now_naive_iso():
    # DB columns are TIMESTAMP WITHOUT TIME ZONE, so do not send timezone-aware values.
    return datetime.now().replace(microsecond=0).isoformat()

NEWS_ITEMS = [
    {
        "title": "رونمایی از نسخه جدید سامانه پایش هوشمند یوتا",
        "slug": "iota-smart-monitoring-platform-release",
        "summary": "یوتا نسخه جدید سامانه پایش هوشمند صنعتی خود را با قابلیت تحلیل بلادرنگ داده‌ها و هشدارهای عملیاتی معرفی کرد.",
        "content_blocks": [
            {
                "type": "paragraph",
                "content": "شرکت یوتا نسخه جدید سامانه پایش هوشمند صنعتی خود را با تمرکز بر تحلیل بلادرنگ داده‌های فرایندی معرفی کرد. این سامانه برای کمک به تیم‌های بهره‌برداری طراحی شده و امکان مشاهده وضعیت تجهیزات، روندهای غیرعادی و هشدارهای مهم را در یک محیط یکپارچه فراهم می‌کند."
            },
            {
                "type": "image",
                "src": "/static/uploads/news-monitoring-platform-01.jpg",
                "alt": "سامانه پایش هوشمند یوتا",
                "caption": "نسخه جدید سامانه پایش هوشمند صنعتی یوتا"
            },
            {
                "type": "paragraph",
                "content": "در نسخه جدید، قابلیت‌های گزارش‌گیری مدیریتی، نمایش شاخص‌های کلیدی عملکرد و اتصال منعطف‌تر به منابع داده صنعتی بهبود یافته است. هدف از این توسعه، کاهش فاصله بین داده خام و تصمیم عملیاتی در محیط‌های صنعتی است."
            },
            {
                "type": "image",
                "src": "/static/uploads/news1.jpg",
                "alt": "داشبورد تحلیل داده صنعتی",
                "caption": "داشبوردهای جدید برای تحلیل سریع‌تر داده‌های تولید"
            },
            {
                "type": "paragraph",
                "content": "این محصول می‌تواند در واحدهای تولیدی، فرایندی و معدنی برای پایش وضعیت، تشخیص روندهای غیرعادی و پشتیبانی از تصمیم‌گیری تیم‌های عملیاتی مورد استفاده قرار گیرد."
            }
        ],
        "seo_metadata": {
            "meta_title": "رونمایی از سامانه پایش هوشمند یوتا",
            "meta_description": "معرفی نسخه جدید سامانه پایش هوشمند صنعتی یوتا با تحلیل بلادرنگ داده‌ها.",
            "meta_keywords": ["یوتا", "پایش هوشمند", "هوش مصنوعی صنعتی", "داشبورد صنعتی"]
        },
        "is_breaking_news": True,
        "is_published": True,
        "published_at": now_naive_iso(),
        "cover_image_id": None
    },
    {
        "title": "آغاز همکاری یوتا در پروژه تحلیل داده‌های فرایندی",
        "slug": "iota-process-data-analysis-collaboration",
        "summary": "یوتا همکاری جدیدی را برای تحلیل داده‌های فرایندی و استخراج شاخص‌های کلیدی عملکرد در یک واحد صنعتی آغاز کرد.",
        "content_blocks": [
            {
                "type": "paragraph",
                "content": "یوتا همکاری جدیدی را با هدف تحلیل داده‌های فرایندی و شناسایی متغیرهای اثرگذار در عملکرد یک واحد صنعتی آغاز کرده است. در این پروژه، داده‌های عملیاتی جمع‌آوری، پاک‌سازی و از منظر آماری و فرایندی بررسی می‌شوند."
            },
            {
                "type": "image",
                "src": "/static/uploads/news-process-data-analysis-01.jpg",
                "alt": "تحلیل داده‌های فرایندی",
                "caption": "تحلیل داده‌های عملیاتی برای شناسایی الگوهای مهم تولید"
            },
            {
                "type": "paragraph",
                "content": "تمرکز این همکاری بر استخراج شاخص‌هایی است که بتوانند وضعیت فرایند را دقیق‌تر توصیف کنند و مبنایی برای توسعه مدل‌های پیش‌بینی و تصمیم‌یار صنعتی باشند. تیم یوتا در این پروژه از ترکیب دانش مهندسی و روش‌های داده‌محور استفاده می‌کند."
            },
            {
                "type": "image",
                "src": "/static/uploads/news-process-data-analysis-02.jpg",
                "alt": "مدل‌سازی داده صنعتی",
                "caption": "خروجی تحلیل داده پایه توسعه مدل‌های هوشمند خواهد بود"
            },
            {
                "type": "paragraph",
                "content": "انتظار می‌رود خروجی این پروژه به بهبود پایش عملکرد، کاهش تصمیم‌گیری‌های مبتنی بر حدس و افزایش شفافیت وضعیت تولید کمک کند."
            }
        ],
        "seo_metadata": {
            "meta_title": "آغاز همکاری یوتا در تحلیل داده‌های فرایندی",
            "meta_description": "شروع همکاری یوتا برای تحلیل داده‌های صنعتی و استخراج شاخص‌های عملکردی فرایند.",
            "meta_keywords": ["تحلیل داده صنعتی", "یوتا", "فرایند صنعتی", "مدل‌سازی"]
        },
        "is_breaking_news": False,
        "is_published": True,
        "published_at": now_naive_iso(),
        "cover_image_id": None
    },
    {
        "title": "انتشار گزارش تازه یوتا درباره تحول دیجیتال صنعتی",
        "slug": "iota-industrial-digital-transformation-report",
        "summary": "گزارش جدید یوتا به چالش‌ها و فرصت‌های پیاده‌سازی تحول دیجیتال در صنایع فرایندی می‌پردازد.",
        "content_blocks": [
            {
                "type": "paragraph",
                "content": "یوتا گزارش تازه‌ای درباره مسیر پیاده‌سازی تحول دیجیتال در صنایع فرایندی منتشر کرد. این گزارش بر اهمیت داده باکیفیت، یکپارچگی سامانه‌ها و نقش هوش مصنوعی در تصمیم‌سازی صنعتی تمرکز دارد."
            },
            {
                "type": "image",
                "src": "/static/uploads/news-digital-transformation-report-01.jpg",
                "alt": "تحول دیجیتال صنعتی",
                "caption": "تحول دیجیتال صنعتی نیازمند اتصال داده، فرایند و تصمیم است"
            },
            {
                "type": "paragraph",
                "content": "در این گزارش تاکید شده است که پروژه‌های دیجیتال زمانی موفق می‌شوند که از نیاز واقعی کاربر و مسئله عملیاتی آغاز شوند. صرفا ساخت داشبورد یا جمع‌آوری داده بدون تعریف مسئله روشن، معمولا به ارزش پایدار منجر نمی‌شود."
            },
            {
                "type": "image",
                "src": "/static/uploads/news-digital-transformation-report-02.jpg",
                "alt": "گزارش تحول دیجیتال یوتا",
                "caption": "تمرکز گزارش بر تبدیل داده صنعتی به تصمیم قابل اقدام است"
            },
            {
                "type": "paragraph",
                "content": "این گزارش برای مدیران صنعتی، تیم‌های فناوری و متخصصان بهره‌برداری تهیه شده و چارچوبی برای حرکت مرحله‌ای از پایش داده تا تصمیم‌یارهای هوشمند ارائه می‌کند."
            }
        ],
        "seo_metadata": {
            "meta_title": "گزارش یوتا درباره تحول دیجیتال صنعتی",
            "meta_description": "انتشار گزارش یوتا درباره چالش‌ها و فرصت‌های تحول دیجیتال در صنایع فرایندی.",
            "meta_keywords": ["تحول دیجیتال صنعتی", "یوتا", "هوش مصنوعی صنعتی", "داده صنعتی"]
        },
        "is_breaking_news": False,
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


def create_news(token: str, news_item: dict) -> None:
    url = f"{API_BASE_URL}/cms/news"
    response = requests.post(
        url,
        json=news_item,
        headers={"Authorization": f"Bearer {token}"},
        timeout=30,
    )

    if response.status_code == 400 and "slug" in response.text.lower():
        print(f"Skipped existing news: {news_item['title']}")
        return

    if response.status_code >= 400:
        print(f"Failed news: {news_item['title']}")
        print(response.status_code, response.text)
        response.raise_for_status()

    print(f"Created news: {news_item['title']}")


def main():
    token = login()
    for news_item in NEWS_ITEMS:
        create_news(token, news_item)
    print("Done. News seeded successfully.")


if __name__ == "__main__":
    main()
