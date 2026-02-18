from dataclasses import dataclass

from app.db import db_context
from app.models import User
from app.services.common import ServiceBase


@dataclass
class UserCreateService(ServiceBase):
    user_id: str
    name: str
    bot: bool

    async def do(
        self,
    ):
        user_db = User(
            id=self.user_id,
            name=self.name,
            bot=self.bot,
        )

        async with db_context() as session:
            session.add(user_db)
            await session.commit()

        return True
