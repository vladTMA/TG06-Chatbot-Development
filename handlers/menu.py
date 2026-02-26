# handlers/menu.py
from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from keyboards.inline import users_menu


router = Router()


@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Добро пожаловать!\nЯ ваш личный финансовый помощник. Выберите раздел:",
        reply_markup=users_menu
    )





