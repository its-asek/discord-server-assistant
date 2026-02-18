from dataclasses import dataclass

from sqlalchemy import select

from app.db import db_context
from app.models import UserWarning
from app.services.common import ServiceBase


@dataclass
class UserWarningDeleteService(ServiceBase):
    server_id: str
    user_id: str
    warning_number: int

    async def do(
        self,
    ):
        stmt = (
            select(UserWarning)
            .where(UserWarning.server_id == self.server_id)
            .where(UserWarning.user_id == self.user_id)
            .order_by(UserWarning.date_time.desc())
            .offset(self.warning_number)
            .limit(1)
        )

        async with db_context() as session:
            user_warning_db = await session.scalar(stmt)

            if user_warning_db is None:
                return False

            await session.delete(user_warning_db)
            await session.commit()
            return True
