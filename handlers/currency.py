# handlers/currency.py
import aiohttp
from aiogram import Router, F
from aiogram.types import CallbackQuery

router = Router()

@router.callback_query(F.data == "currency")
async def exchange_rates(callback: CallbackQuery):
    url = "https://open.er-api.com/v6/latest/USD"

    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(url) as resp:
                data = await resp.json()
        except Exception:
            await callback.message.answer("Ошибка: сервер валют не отвечает.")
            await callback.answer()
            return

    # Проверяем статус
    if data.get("result") != "success":
        await callback.message.answer("Ошибка API. Попробуйте позже.")
        await callback.answer()
        return

    rates = data.get("rates", {})
    usd_to_rub = rates.get("RUB")
    usd_to_eur = rates.get("EUR")

    if usd_to_rub is None or usd_to_eur is None:
        await callback.message.answer("Ошибка: нужные валюты недоступны.")
        await callback.answer()
        return

    # EUR → RUB
    eur_to_rub = usd_to_rub / usd_to_eur

    await callback.message.answer(
        f"1 USD = {usd_to_rub:.2f} RUB\n"
        f"1 USD = {usd_to_eur:.2f} EUR\n"
        f"1 EUR = {eur_to_rub:.2f} RUB"
    )

    await callback.answer()
