"""
Railway'da BIR XIL servis ichida ham Telegram bot, ham web panelni
birga ishga tushiradi. Bot alohida thread'da polling qiladi,
web panel asosiy thread'da uvicorn orqali ishlaydi.

Ishga tushirish: python run.py
"""
import threading
import logging

import uvicorn

from app.config import PORT
from app.bot import build_application
from app.db import init_db

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


def run_bot():
    """Telegram botni alohida thread ichida, o'z event loop'i bilan ishga tushiradi."""
    import asyncio
    asyncio.set_event_loop(asyncio.new_event_loop())
    application = build_application()
    logger.info("Telegram bot (polling) thread ichida ishga tushdi...")
    application.run_polling(allowed_updates=["message", "callback_query"], close_loop=False)


def main():
    init_db()

    bot_thread = threading.Thread(target=run_bot, daemon=True)
    bot_thread.start()

    logger.info(f"Web panel {PORT} portda ishga tushmoqda...")
    uvicorn.run("app.web.main:app", host="0.0.0.0", port=PORT)


if __name__ == "__main__":
    main()
