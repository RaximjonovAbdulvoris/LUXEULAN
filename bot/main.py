import logging

from telegram import Update
from telegram.error import Conflict, NetworkError, TimedOut
from telegram.ext import Application, CommandHandler, ContextTypes, PicklePersistence, ConversationHandler, filters
from telegram.request import HTTPXRequest

from bot.config import BOT_TOKEN
from bot.handlers.brand import build_brand_conversation
from bot.handlers.driver import build_driver_conversation
from bot.handlers.operator import register_operator_handlers
from bot.handlers.start import build_payout_handler, start
from bot.warmup import warmup_templates
from bot.handlers.info import register_info

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logging.getLogger("httpx").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)


async def on_error(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Global error handler.

    - Conflict (another bot instance polling): warn once, do not spam tracebacks.
    - Network/Timeout: warn briefly, the polling loop will recover automatically.
    - Other errors: full traceback + a friendly message to the user if possible.
    """
    err = context.error

    if isinstance(err, Conflict):
        logger.warning(
            "Conflict: another instance is polling with the same bot token. "
            "Check Render: stop duplicate services or wait for the old container "
            "to drain."
        )
        return

    if isinstance(err, (NetworkError, TimedOut)):
        logger.warning("Network/Timeout while polling: %s", err)
        return

    logger.error("Unhandled error: %s", err, exc_info=err)
    try:
        if isinstance(update, Update) and update.effective_chat:
            await context.bot.send_message(
                chat_id=update.effective_chat.id,
                text=(
                    "⚠️ Texnik xatolik yuz berdi. Iltimos, qaytadan urinib ko'ring "
                    "yoki /start bosing."
                ),
            )
    except Exception:
        pass


def main() -> None:
    request = HTTPXRequest(
        connection_pool_size=20,
        connect_timeout=30.0,
        read_timeout=60.0,
        write_timeout=60.0,
        pool_timeout=10.0,
    )
    get_updates_request = HTTPXRequest(
        connection_pool_size=8,
        connect_timeout=30.0,
        read_timeout=40.0,
        write_timeout=40.0,
    )

    import os
    from pathlib import Path
    if not BOT_TOKEN:
        raise SystemExit("TELEGRAM_BOT_TOKEN sozlanmagan.")
    directory = Path(os.environ.get("PERSIST_DIR") or Path(__file__).resolve().parents[1] / "runtime")
    directory.mkdir(parents=True, exist_ok=True)
    persist_path = directory / "bot_persistence.pkl"
    persistence = PicklePersistence(filepath=persist_path)

    app = (
        Application.builder()
        .token(BOT_TOKEN)
        .persistence(persistence)
        .request(request)
        .get_updates_request(get_updates_request)
        .post_init(warmup_templates)
        .build()
    )

    register_info(app)


    app.add_handler(build_payout_handler())
    driver = build_driver_conversation()
    brand = build_brand_conversation()
    app.add_handler(ConversationHandler(
        entry_points=[CommandHandler("start", start, filters.ChatType.PRIVATE)] + driver.entry_points + brand.entry_points,
        states={**driver.states, **brand.states},
        fallbacks=driver.fallbacks, name="application_form", persistent=True, allow_reentry=True,
    ))
    register_operator_handlers(app)
    app.add_error_handler(on_error)

    logger.info("🚖 LUXE TAXI bot ishga tushdi...")
    app.run_polling(allowed_updates=["message", "callback_query"])


if __name__ == "__main__":
    main()
