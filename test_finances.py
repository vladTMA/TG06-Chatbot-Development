# test_finances.py
import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

from db import init_db
from handlers.fin_advices import router as finances_router

load_dotenv()
logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

bot = Bot(TOKEN)
dp = Dispatcher()

# Подключаем только модуль личных финансов
dp.include_router(finances_router)

async def main():
    init_db()  # создаём таблицы
    print("Тестовый режим: FSM личных финансов запущен.")
    await dp.start_polling(bot)



if __name__ == "__main__":
    asyncio.run(main())
