import aiohttp
import asyncio


async def get_currency(currency_name: str):
    currency_name = currency_name.strip().lower()
    url = f"https://api.frankfurter.dev/v2/rate/{currency_name}/rub"

    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=15)) as session:
        async with session.get(url) as response:
            response.raise_for_status()
            res = await response.json()
            return res["rate"]




async def get_currency_by_date(currency_name: str, date: str):
    
    currency_name = currency_name.strip().lower()
    url = f"https://api.frankfurter.dev/v2/rate/{currency_name}/rub"

    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=15)) as session:
        async with session.get(url, params={"date": date}) as response:
            response.raise_for_status()
            res = await response.json()
            return res["rate"]



