import os

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()

CHANNEL = os.environ.get("CHANNEL", "")

DRIVER_GROUPS = [value for i in range(1, 5)
                 if (value := os.environ.get(f"DRIVER_GROUP_{i}", "").strip())]

BRAND_GROUP = os.environ.get("BRAND_GROUP", "").strip()

ARCHIVE_GROUP = os.environ.get("ARCHIVE_GROUP", "")
OTHER_PARK_GROUP = os.environ.get("OTHER_PARK_GROUP", "").strip()

TEMPLATES_DIR = os.path.join(os.path.dirname(__file__), "templates")


def template_path(name: str) -> str | None:
    for ext in ("jpg", "jpeg", "png"):
        p = os.path.join(TEMPLATES_DIR, f"{name}.{ext}")
        if os.path.exists(p):
            return p
    return None
