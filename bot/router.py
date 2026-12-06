import asyncio
from datetime import datetime

import aiohttp
from aiogram import F, Router
from aiogram.filters import Command, CommandObject, CommandStart
from aiogram.types import CallbackQuery, Message

from core.api_currency import get_currency, get_currency_by_date
from core.db_manager import DbManager
from core.user_service import UserService
from bot.keyboards import CURRENCIES, currency_keyboard, main_keyboard


router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    
    if message.from_user is None:
        return

    async with DbManager() as db:
        await UserService(db).register_user(message.from_user.id)

    await message.answer("Привет! Выберите действие в меню:",reply_markup=main_keyboard(),)


@router.message(F.text == "Выбор валюты")
async def choose_currency(message: Message):
    await message.answer("Выберите валюту:", reply_markup=currency_keyboard())


@router.message(F.text == "Получить валюту")
async def show_currency(message: Message):


    async with DbManager() as db:
        currency_name = await UserService(db).get_user_currency(message.from_user.id)

    if currency_name is None:
        await message.answer("Сначала выберите валюту:", reply_markup=currency_keyboard())
        return

    try:
        rate = await get_currency(currency_name)
    except (aiohttp.ClientError, asyncio.TimeoutError):
        await message.answer("Не удалось получить курс валюты. Попробуйте позже.")
        return

    await message.answer(f"1 {currency_name.upper()} = {rate:.4f} RUB")


@router.message(Command("currency"))
async def show_currency_by_date(message: Message, command: CommandObject):

    if not command.args:
        await message.answer("Укажите дату: /currency 15.01.2024")
        return

    try:
        requested_date = datetime.strptime(command.args.strip(), "%d.%m.%Y").date()
    except ValueError:
        await message.answer("Неверная дата. Используйте формат ДД.ММ.ГГГГ, например /currency 15.01.2024")
        return

    async with DbManager() as db:
        currency_name = await UserService(db).get_user_currency(message.from_user.id)

    if currency_name is None:
        await message.answer("Сначала выберите валюту:", reply_markup=currency_keyboard())
        return

    try:
        rate = await get_currency_by_date(currency_name, requested_date.isoformat())
    except aiohttp.ClientResponseError as exc:
        if exc.status in (404, 422):
            await message.answer("Курс выбранной валюты на эту дату недоступен.")
        else:
            await message.answer("Не удалось получить курс валюты. Попробуйте позже.")
        return
    except (aiohttp.ClientError, asyncio.TimeoutError):
        await message.answer("Не удалось получить курс валюты. Попробуйте позже.")
        return

    await message.answer(
        f"Курс на {requested_date:%d.%m.%Y}:\n1 {currency_name.upper()} = {rate:.4f} RUB"
    )


@router.callback_query(F.data.startswith("currency:"))
async def change_currency(callback: CallbackQuery):
    currency_name = (callback.data or "").partition(":")[2]
    if currency_name not in CURRENCIES:
        await callback.answer("Эта валюта недоступна.", show_alert=True)
        return

    async with DbManager() as db:
        await UserService(db).add_currency(callback.from_user.id, currency_name)

    await callback.answer(f"Выбрана валюта: {currency_name}. Настройка сохранена.", show_alert=True)
