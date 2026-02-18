from contextlib import asynccontextmanager

from sqlalchemy.ext.asyncio import (
    async_sessionmaker,
    create_async_engine,
)

from app.config import main_config


engine = create_async_engine(
    main_config.get_db_url(),
    echo=main_config.DB_ECHO,
)
Session = async_sessionmaker(
    engine,
    autocommit=False,
    autoflush=False,
)


@asynccontextmanager
async def db_context():
    async with Session() as session:
        yield session
        await session.rollback()


# Example of use
#
# import db_context
#
# async with db_context() as session:
#     await session.commit()
