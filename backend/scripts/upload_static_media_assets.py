import os
import sys
import mimetypes
from pathlib import Path

import requests


API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000/api/v1")
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "admin@iota.com")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "123456")

# Inside your Docker backend container this is probably app/static/uploads.
# You can override it with:
# UPLOADS_DIR="src/app/static/uploads" python scripts/upload_static_media_assets.py
UPLOADS_DIR = Path(os.getenv("UPLOADS_DIR", "src/static/uploads"))

FILES_TO_UPLOAD = [
    "3d-rendering-geometric-glass-shape.jpg",
    "activeclay.jpg",
    "dri.jpg",
    "geo.png",
    "petro2.jpg",
    "Rec_0004.gif",
]


def get_mime_type(file_path: Path) -> str:
    mime_type, _ = mimetypes.guess_type(file_path.name)

    if mime_type:
        return mime_type

    suffix = file_path.suffix.lower()

    if suffix in [".jpg", ".jpeg"]:
        return "image/jpeg"

    if suffix == ".png":
        return "image/png"

    if suffix == ".gif":
        return "image/gif"

    return "application/octet-stream"


def login() -> str:
    url = f"{API_BASE_URL}/auth/login"

    response = requests.post(
        url,
        data={
            "username": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD,
        },
        timeout=30,
    )

    if response.status_code != 200:
        print("❌ Login failed")
        print("URL:", url)
        print("Status:", response.status_code)
        print("Response:", response.text)
        sys.exit(1)

    data = response.json()

    access_token = data.get("access_token")
    if not access_token:
        print("❌ Login response did not include access_token")
        print(data)
        sys.exit(1)

    return access_token


def upload_file(file_path: Path, token: str):
    url = f"{API_BASE_URL}/media/upload"

    headers = {
        "Authorization": f"Bearer {token}",
    }

    mime_type = get_mime_type(file_path)

    with file_path.open("rb") as f:
        files = {
            "file": (file_path.name, f, mime_type),
        }

        response = requests.post(
            url,
            headers=headers,
            files=files,
            timeout=60,
        )

    if response.status_code not in (200, 201):
        print(f"❌ Failed: {file_path.name}")
        print("MIME:", mime_type)
        print("Status:", response.status_code)
        print("Response:", response.text)
        return None

    asset = response.json()

    print(f"✅ Uploaded: {file_path.name}")
    print(f"   ID:  {asset.get('id')}")
    print(f"   URL: {asset.get('file_url')}")
    print(f"   MIME: {asset.get('mime_type')}")

    return asset


def main():
    print("API_BASE_URL:", API_BASE_URL)
    print("UPLOADS_DIR:", UPLOADS_DIR.resolve())

    if not UPLOADS_DIR.exists():
        print(f"❌ Uploads folder not found: {UPLOADS_DIR.resolve()}")
        print()
        print("Try one of these:")
        print('UPLOADS_DIR="app/static/uploads" python scripts/upload_static_media_assets.py')
        print('UPLOADS_DIR="src/app/static/uploads" python scripts/upload_static_media_assets.py')
        sys.exit(1)

    token = login()

    uploaded_assets = []

    for file_name in FILES_TO_UPLOAD:
        file_path = UPLOADS_DIR / file_name

        if not file_path.exists():
            print(f"⚠️ Skipped, file not found: {file_path}")
            continue

        asset = upload_file(file_path, token)

        if asset:
            uploaded_assets.append(asset)

    print()
    print("Done.")
    print(f"Uploaded {len(uploaded_assets)} media assets.")

    if uploaded_assets:
        print()
        print("Media asset IDs:")
        for asset in uploaded_assets:
            name = asset.get("original_name") or asset.get("file_name")
            print(f"{name}: {asset.get('id')}")


if __name__ == "__main__":
    main()