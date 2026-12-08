from html import escape
from bot.branding import PAYOUT_BOT, contact_text
from telegram import ReplyKeyboardMarkup, Update
from telegram.ext import ContextTypes, ConversationHandler, MessageHandler, filters

MENU_DRIVER = "📝 Ulanish uchun Ariza"
MENU_BRAND = "🎨 Brend Ariza"
MENU_PAYOUT = "💰 PUL YECHISH BOTI"

MAIN_KEYBOARD = ReplyKeyboardMarkup(
    [
        [MENU_DRIVER],
        [MENU_BRAND],
        *([[MENU_PAYOUT]] if PAYOUT_BOT else []),
        ["📞 Bog'lanish uchun"],
        ["📍 Ofis manzili"],
    ],
    resize_keyboard=True,
)

WELCOME_TEXT = (
    "🚖 *LUXE TAXI* botiga xush kelibsiz!\n\n"
    "Quyidagi menyulardan birini tanlang:\n\n"
    "📝 *Ulanish uchun Ariza* — Haydovchilik uchun ariza\n"
    "🎨 *Brend Ariza* — Mashinangizni brendlash uchun ariza\n"
    "📞 *Bog‘lanish uchun* — Aloqa ma’lumotlari\n"
    "📍 *Ofis manzili* — Ofis rasmi, manzili va xarita"
)



async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    context.user_data.clear()
    await update.message.reply_text(
        WELCOME_TEXT,
        parse_mode="Markdown",
        reply_markup=MAIN_KEYBOARD,
    )
    return ConversationHandler.END


async def show_payout(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        ("💰 Pul yechish boti: " + escape(PAYOUT_BOT) + "\n\n" if PAYOUT_BOT else "") + contact_text(),
        parse_mode="HTML",
        reply_markup=MAIN_KEYBOARD,
        disable_web_page_preview=True,
    )


def build_payout_handler() -> MessageHandler:
    return MessageHandler(filters.Regex(f"^{MENU_PAYOUT}$"), show_payout)


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    context.user_data.clear()
    await update.message.reply_text(
        "❌ Bekor qilindi. Qaytadan boshlash uchun /start bosing.",
        reply_markup=MAIN_KEYBOARD,
    )
    return ConversationHandler.END
