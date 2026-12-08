"""Only LUXE contacts are configured here; missing values stay unpublished."""
import os
from html import escape

BRAND_NAME = "LUXE TAXI"
SUPPORT_PHONE = os.environ.get("SUPPORT_PHONE", "").strip()
TELEGRAM_ADMIN = os.environ.get("TELEGRAM_ADMIN", "").strip()
CHANNEL_URL = os.environ.get("CHANNEL_URL", "").strip()
INSTAGRAM_URL = os.environ.get("INSTAGRAM_URL", "").strip()
PAYOUT_BOT = os.environ.get("PAYOUT_BOT", "").strip()
OFFICE_ADDRESS = os.environ.get("OFFICE_ADDRESS", "").strip()
OFFICE_LANDMARK = os.environ.get("OFFICE_LANDMARK", "").strip()
OFFICE_MAP_URL = os.environ.get("OFFICE_MAP_URL", "").strip()
PENDING = "Ma’lumot tez orada qo‘shiladi."


def contact_text():
    lines = [f"<b>{BRAND_NAME} — bog‘lanish uchun</b>"]
    for label, value in (("☎️ Aloqa", SUPPORT_PHONE), ("📨 Telegram", TELEGRAM_ADMIN),
                         ("📣 Telegram kanal", CHANNEL_URL), ("📸 Instagram", INSTAGRAM_URL)):
        if value:
            lines.append(f"{label}: {escape(value)}")
    return "\n\n".join(lines if len(lines) > 1 else lines + [PENDING])


def office_text():
    lines = [f"<b>{BRAND_NAME} — ofis manzili</b>"]
    if OFFICE_ADDRESS:
        lines.append("📍 " + escape(OFFICE_ADDRESS))
    if OFFICE_LANDMARK:
        lines.append("Mo‘ljal: " + escape(OFFICE_LANDMARK))
    return "\n\n".join(lines if len(lines) > 1 else lines + [PENDING])
