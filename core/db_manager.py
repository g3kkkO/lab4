from core.repositories import UserRepositories, CurrencyRepositories
from sqlalchemy.ext.asyncio import AsyncSession
from core.db import SessionLocal
from typing import Callable


class DbManager:
    
    def __init__(self, session_factory: Callable[[], AsyncSession] = SessionLocal):
        self.session_factory = session_factory
        self.session: AsyncSession | None = None
        self.users: UserRepositories | None = None
        self.currencies: CurrencyRepositories | None = None
        
        
    async def __aenter__(self) -> "DbManager":
        self.session = self.session_factory()
        self.users = UserRepositories(self.session)
        self.currencies = CurrencyRepositories(self.session)
        return self 
    
    async def __aexit__(self, *args) -> None:
        if self.session:
            await self.session.rollback()
            await self.session.close()

    async def commit(self) -> None:
        if self.session:
            await self.session.commit()
