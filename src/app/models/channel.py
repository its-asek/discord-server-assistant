from typing import TYPE_CHECKING

from sqlalchemy import (
    ForeignKey,
    String,
    select,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.db import db_context

from .base import Base

if TYPE_CHECKING:
    from ..models import Server


class Channel(Base):
    __tablename__ = "channel"
    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
    )
    server_id: Mapped[str] = mapped_column(ForeignKey("server.id"))
    name: Mapped[str]

    server: Mapped["Server"] = relationship(back_populates="channels")

    @classmethod
    async def check_if_exist(
        cls,
        channel_id: str,
    ):
        stmt = select(cls.id).where(cls.id == channel_id)
        async with db_context() as session:
            result = await session.scalar(stmt)

            if result is None:
                return False
            else:
                return True
