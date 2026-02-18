import uuid
from typing import TYPE_CHECKING

from sqlalchemy import (
    ForeignKey,
    select,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.db import db_context

from .base import Base


if TYPE_CHECKING:
    from ..models import Server


class ServerRule(Base):
    __tablename__ = "server_rule"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    server_id: Mapped[str | None] = mapped_column(
        ForeignKey("server.id"),
        nullable=True,
    )
    number: Mapped[int]
    text: Mapped[str]

    server: Mapped["Server"] = relationship()

    @classmethod
    async def check_if_exist(
        cls,
        server_id: str,
        number: int,
    ):
        stmt = (
            select(cls.id).where(cls.server_id == server_id).where(cls.number == number)
        )
        async with db_context() as session:
            result = await session.scalar(stmt)

            if result is None:
                return False
            else:
                return True
