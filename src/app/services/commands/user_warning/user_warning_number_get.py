from dataclasses import dataclass

from sqlalchemy import (
    select,
    func,
)

from app.db import db_context
from app.models import UserWarning
from app.services.common import ServiceBase


@dataclass
class UserWarningNumberGetService(ServiceBase):
    server_id: str
    user_id: str

    async def do(
        self,
    ):
        stmt = (
            select(func.count(UserWarning.id).label("warning_count"))
            .where(UserWarning.server_id == self.server_id)
            .where(UserWarning.user_id == self.user_id)
        )

        async with db_context() as session:
            return await session.scalar(stmt)
