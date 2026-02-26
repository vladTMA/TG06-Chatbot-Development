# handlers/registration.py
from aiogram import Router, F
from aiogram.types import CallbackQuery
from db import init_db

router = Router()
conn, cursor = init_db()

@router.callback_query(F.data == "register")
async def registration(callback: CallbackQuery):
    telegram_id = callback.from_user.id
    name = callback.from_user.full_name

    cursor.execute("SELECT * FROM users WHERE telegram_id = ?", (telegram_id,))
    user = cursor.fetchone()

    if user:
        await callback.message.answer("Вы уже зарегистрированы! 👥")
    else:
        cursor.execute(
            "INSERT INTO users (telegram_id, name) VALUES (?, ?)",
            (telegram_id, name)
        )
        conn.commit()
        await callback.message.answer("Успешная регистрация 🔗")

    await callback.answer()
