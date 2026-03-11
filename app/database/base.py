from sqlalchemy.ext.asyncio import (
    async_sessionmaker,
    create_async_engine,
    AsyncSession
)


DATABASE_URL = "sqlite+aiosqlite:///./test.db"


async_engine = create_async_engine(DATABASE_URL, echo=True)
async_session = async_sessionmaker(async_engine)


async def get_async_session() -> AsyncSession:
    async with async_session() as session:
        yield session