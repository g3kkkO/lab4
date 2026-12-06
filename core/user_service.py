from core.db_manager import DbManager
from core.models import User


class UserService:
    
    def __init__(self, db: DbManager):
        self.db = db
        
    
    async def register_user(self, user_chat_id: int) -> User:
        
        user = await self.db.users.find_user_by_chat_id(user_chat_id)
        
        if user is not None:
            return user

        user = await self.db.users.create_user(user_chat_id=user_chat_id)
        await self.db.commit()
        return user
    

    async def get_user_currency(self, user_chat_id: int) -> str | None:
        user = await self.register_user(user_chat_id)
        if user.currency_id is None:
            return None

        currency = await self.db.currencies.find_currency_by_id(user.currency_id)
        if currency is None:
            return None

        return currency.currency_name

    async def add_currency(self, user_chat_id: int, currency_name: str) -> User:
        user = await self.db.users.find_user_by_chat_id(user_chat_id)
        currency_name = currency_name.strip().upper()
        

        currency = await self.db.currencies.find_currency_by_name(currency_name=currency_name)


        user.currency_id = currency.currency_id

        await self.db.commit()
        return user
        
        

