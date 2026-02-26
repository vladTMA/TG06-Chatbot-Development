# inline.py
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


users_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="Регистрация 📝",
                callback_data="register"
            )
        ],
        [
            InlineKeyboardButton(
                text="Курсы валют 💱",
                callback_data="currency"
            )
        ],
        [
            InlineKeyboardButton(
                text="Советы по экономии 💡",
                callback_data="advices"
            )
        ],
        [
            InlineKeyboardButton(
                text="Личные финансы 💼",
                callback_data="finances"
            )
        ],
    ]
)





