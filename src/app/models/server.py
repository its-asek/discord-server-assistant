from typing import TYPE_CHECKING

from sqlalchemy import (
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
    from ..models import Channel


class Server(Base):
    __tablename__ = "server"
    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
    )
    name: Mapped[str]

    channels = relationship("Channel", back_populates="server")

    @classmethod
    async def check_if_exist(
        cls,
        server_id: str,
    ):
        stmt = select(cls.id).where(cls.id == server_id)
        async with db_context() as session:
            result = await session.scalar(stmt)

            if result is None:
                return False
            else:
                return True
