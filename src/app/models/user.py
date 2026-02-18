from sqlalchemy import (
    String,
    select,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
)

from app.db import db_context

from .base import Base


class User(Base):
    __tablename__ = "user"
    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
    )
    name: Mapped[str]
    bot: Mapped[bool]

    @classmethod
    async def check_if_exist(
        cls,
        user_id: str,
    ):
        stmt = select(cls.id).where(cls.id == user_id)
        async with db_context() as session:
            result = await session.scalar(stmt)

            if result is None:
                return False
            else:
                return True
