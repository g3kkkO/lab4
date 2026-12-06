import asyncio
import os
from pathlib import Path
from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession
from dotenv import load_dotenv
from core.db import engine, init_db
from bot.router import router
from aiogram.types import BotCommand

load_dotenv(Path(__file__).with_name(".env"))

dp = Dispatcher()
dp.include_router(router)


async def main():
    token = os.getenv("BOT_TOKEN")

    proxy_url = os.getenv("PROXY_URL") or None
    session = AiohttpSession(proxy=proxy_url)
    bot = Bot(token=token, session=session)
    await bot.set_my_commands([BotCommand(command="start",description="Запустить бота и открыть меню",),BotCommand(command="currency",    description="Курс на дату: /currency 15.01.2024",)])
    try:
        async with bot.context():
            await init_db()
            await bot.delete_webhook(drop_pending_updates=True)
            await dp.start_polling(bot, close_bot_session=False)
    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
