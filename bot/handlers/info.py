from pathlib import Path

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes, MessageHandler, filters


from bot.branding import contact_text, office_text, OFFICE_MAP_URL

OFFICE_PHOTO = Path(__file__).resolve().parents[1] / "templates" / "office.jpg"


async def show_contact(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    await update.message.reply_text(
        contact_text(),
        parse_mode="HTML",
        disable_web_page_preview=True,
    )


async def show_office(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    keyboard = (InlineKeyboardMarkup([[InlineKeyboardButton("Xaritada ochish", url=OFFICE_MAP_URL)]])
                if OFFICE_MAP_URL else None)
    if not OFFICE_PHOTO.is_file():
        await update.message.reply_text(office_text(), parse_mode="HTML", reply_markup=keyboard)
        return
    with OFFICE_PHOTO.open("rb") as photo:
        await update.message.reply_photo(
            photo=photo,
            caption=office_text(),
            parse_mode="HTML",
            reply_markup=keyboard,
        )


def register_info(app):
    app.add_handler(
        MessageHandler(
            filters.ChatType.PRIVATE
            & filters.Regex(r"^📞 Bog'lanish uchun$"),
            show_contact,
        )
    )

    app.add_handler(
        MessageHandler(
            filters.ChatType.PRIVATE
            & filters.Regex(r"^📍 Ofis manzili$"),
            show_office,
        )
    )
