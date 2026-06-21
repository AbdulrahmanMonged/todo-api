from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import declarative_base

from settings import settings

DB_URI = settings.db_uri

engine = create_async_engine(DB_URI)
db_session_factory = async_sessionmaker(engine, expire_on_commit=True)

Base = declarative_base()


async def get_db():
    db = db_session_factory()
    try:
        yield db
    except Exception as e:
        await db.rollback()
        raise e
    finally:
        await db.close()


db_dependency = Annotated[AsyncSession, Depends(get_db)]
