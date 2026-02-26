# handlers/fin_advices.py
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from states.finances import FinancesForm
from db import init_db

import random

router = Router()
conn, cursor = init_db()

# --- Советы по экономии ---
@router.callback_query(F.data == "advices")
async def send_tips(callback: CallbackQuery):
    tips = [
        "Совет 1: Ведите бюджет и следите за своими расходами.",
        "Совет 2: Откладывайте часть доходов на сбережения.",
        "Совет 3: Покупайте товары по скидкам и распродажам."
    ]
    await callback.message.answer(random.choice(tips))
    await callback.answer()

# --- Личные финансы (FSM) ---
@router.callback_query(F.data == "finances")
async def finances_start(callback: CallbackQuery, state: FSMContext):
    await state.set_state(FinancesForm.category1)
    await callback.message.answer("Введите первую категорию расходов:")
    await callback.answer()

@router.message(FinancesForm.category1)
async def finances_cat1(message: Message, state: FSMContext):
   await state.update_data(category1 = message.text)
   await state.set_state(FinancesForm.expenses1)
   await message.reply("Введите расходы для категории 1:")

@router.message(FinancesForm.expenses1)
async def finances_exp1(message: Message, state: FSMContext):
   await state.update_data(expenses1 = float(message.text))
   await state.set_state(FinancesForm.category2)
   await message.reply("Введите вторую категорию расходов:")

@router.message(FinancesForm.category2)
async def finances_cat2(message: Message, state: FSMContext):
   await state.update_data(category2 = message.text)
   await state.set_state(FinancesForm.expenses2)
   await message.reply("Введите расходы для категории 2:")

@router.message(FinancesForm.expenses2)
async def finances_exp2(message: Message, state: FSMContext):
   await state.update_data(expenses2 = float(message.text))
   await state.set_state(FinancesForm.category3)
   await message.reply("Введите третью категорию расходов:")

@router.message(FinancesForm.category3)
async def finances_cat3(message: Message, state: FSMContext):
   await state.update_data(category3 = message.text)
   await state.set_state(FinancesForm.expenses3)
   await message.reply("Введите расходы для категории 3:")

@router.message(FinancesForm.expenses3)
async def finances_exp3(message: Message, state: FSMContext):
   data = await state.get_data()
   telegram_id = message.from_user.id

   cursor.execute(
       """ UPDATE users SET 
            category1 = ?, expenses1 = ?, 
            category2 = ?, expenses2 = ?, 
            category3 = ?, expenses3 = ? 
           WHERE telegram_id = ? 
           """,
           ( data["category1"], data["expenses1"],
             data["category2"], data["expenses2"],
             data["category3"], float(message.text),
             telegram_id
           )
   )
   conn.commit()

   await state.clear()
   await message.answer("Данные сохранены! 💼")



