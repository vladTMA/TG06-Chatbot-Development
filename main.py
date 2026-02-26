# main.py
import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from db import init_db
from dotenv import load_dotenv
from handlers.menu import router as menu_router
from handlers.fin_advices import router as finances_router
from handlers.registration import router as registration_router
from handlers.currency import router as currency_router

load_dotenv()
logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

bot = Bot(TOKEN)
dp = Dispatcher()

# Подключаем роутеры
dp.include_router(menu_router)
dp.include_router(currency_router)
dp.include_router(finances_router)
dp.include_router(registration_router)


# --- RUN/ ЗАПУСК ---
async def main():
    init_db()
    await dp.start_polling(bot)

if __name__ == '__main__':
    init_db()
    asyncio.run(main())
