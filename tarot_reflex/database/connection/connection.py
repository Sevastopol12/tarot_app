import os

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from dotenv import load_dotenv
from contextlib import asynccontextmanager


load_dotenv()

engine = create_async_engine(
    url=os.getenv("DATABASE_URL", "missing"),
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True,
    pool_recycle=1800,
)

AsyncSessionLocal: AsyncSession = async_sessionmaker(
    autoflush=False, autocommit=False, bind=engine
)

@asynccontextmanager
async def get_async_session():
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except:
            await session.rollback()
            raise
        finally:
            await session.close()


