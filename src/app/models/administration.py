from typing import TYPE_CHECKING

from discord import Message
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


class Administration(Base):
    __tablename__ = "administration"
    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
    )  # It's id of role from server
    server_id: Mapped[str] = mapped_column(ForeignKey("server.id"))
    role_name: Mapped[str]

    server: Mapped["Server"] = relationship()

    @classmethod
    async def check_if_exist(
        cls,
        role_id: str,
    ):
        stmt = select(cls.id).where(cls.id == role_id)
        async with db_context() as session:
            result = await session.scalar(stmt)

            if result is None:
                return False
            else:
                return True

    @classmethod
    async def check_if_user_is_admin(
        cls,
        message: Message,
    ):
        async with db_context() as session:
            stmt = select(cls.id).where(cls.server_id == str(message.guild.id))

            admin_roles_ids = [str(role_id) for role_id in await session.scalars(stmt)]

            for role in message.author.roles:
                if str(role.id) in admin_roles_ids:
                    return True

        return False
