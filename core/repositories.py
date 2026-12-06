from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from core.models import User, Currency

from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from core.models import User, Currency


class UserRepositories:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_user(self, user_chat_id: int, currency_id: Optional[int] = None) -> User:
        user = User(user_chat_id=user_chat_id, currency_id=currency_id)

        self.session.add(user)
        await self.session.flush()
        return user

    async def find_user_by_id(self, user_id: int) -> Optional[User]:
        return await self.session.get(User, user_id)

    async def find_user_by_chat_id(self, user_chat_id: int) -> Optional[User]:
        return await self.session.scalar(select(User).where(User.user_chat_id == user_chat_id))


    async def update_currency(self, chat_id: int, currency_id: Optional[int]) -> Optional[User]:
        user = await self.find_user_by_chat_id(chat_id)
        if user is None:
            return None

        user.currency_id = currency_id
        await self.session.flush()
        return user

    async def delete_user(self, user_obj: User) -> None:
        await self.session.delete(user_obj)


class CurrencyRepositories:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_currency(self, currency_name: str) -> Currency:
        currency = Currency(currency_name=currency_name)

        self.session.add(currency)
        await self.session.flush()
        return currency

    async def find_currency_by_id(self, currency_id: int) -> Optional[Currency]:
        return await self.session.get(Currency, currency_id)

    async def find_currency_by_name(self, currency_name: str) -> Optional[Currency]:
        return await self.session.scalar(select(Currency).where(Currency.currency_name == currency_name))

    async def update_currency_name(self, currency_id: int, currency_name: str) -> Optional[Currency]:
        currency = await self.session.get(Currency, currency_id)
        if currency is None:
            return None

        currency.currency_name = currency_name
        await self.session.flush()
        return currency

    async def delete_currency(self, currency_obj: Currency) -> None:
        await self.session.delete(currency_obj)
