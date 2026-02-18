from dataclasses import dataclass

from sqlalchemy import select

from app.db import db_context
from app.models import UserWarning
from app.services.common import ServiceBase


@dataclass
class UserWarningListGetService(ServiceBase):
    server_id: str
    user_id: str

    async def do(
        self,
    ):
        stmt = (
            select(
                UserWarning.date_time,
                UserWarning.type,
            )
            .where(UserWarning.server_id == self.server_id)
            .where(UserWarning.user_id == self.user_id)
            .order_by(UserWarning.date_time.desc())
        )

        async with db_context() as session:
            result = await session.execute(stmt)
            warnings_db = result.all()
            number = 1
            warnings_list = []
            for warning in warnings_db:
                warnings_list.append(
                    dict(
                        number=number,
                        date_time=warning.date_time,
                        type=warning.type,
                    )
                )
                number += 1

            return warnings_list
