from sqlalchemy.ext.asyncio import async_sessionmaker,create_async_engine, AsyncSession
from config import setting
from core.models import Base




engine = create_async_engine(setting.DATABASE_URL, echo=True, future=True)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)



async def get_session() -> AsyncSession:
    async with SessionLocal() as session:
        yield session
        
        
async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        
