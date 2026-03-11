from contextlib import asynccontextmanager

from fastapi import FastAPI
import uvicorn

from app.api.handlers.notification import router as notification_router
from app.models.notification import Base
from app.database.base import async_engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    print("База данных готова, таблицы созданы.")
    
    yield  
    
    await async_engine.dispose()
    print("Соединение с базой закрыто.")

app = FastAPI(lifespan=lifespan)

app.include_router(notification_router)


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app", 
        host="127.0.0.1", 
        port=8000,
        reload=True
    )
    
    