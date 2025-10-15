import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from bot.config import BOT_TOKEN

from bot.handlers.commands import router as commands_router
from bot.handlers.guid_book import router as guid_book_router
from bot.handlers.promo import router as promo_router
from bot.handlers.consultation import router as consultation_router
from bot.handlers.admin import router as admin_router

from webapp.database import init_db

async def main():
    logging.basicConfig(level=logging.INFO)
    init_db()

    storage = MemoryStorage()
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher(storage=storage)

    dp.include_router(commands_router)
    dp.include_router(guid_book_router)
    dp.include_router(promo_router)
    dp.include_router(consultation_router)
    dp.include_router(admin_router)

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
