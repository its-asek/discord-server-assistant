from dataclasses import dataclass

from sqlalchemy import select

from app.db import db_context
from app.models import ServerRule
from app.services.common import ServiceBase


@dataclass
class ServerRuleListGetService(ServiceBase):
    server_id: str

    async def do(
        self,
    ):
        stmt = (
            select(
                ServerRule.number,
                ServerRule.text,
            )
            .where(ServerRule.server_id == self.server_id)
            .order_by(ServerRule.number.asc())
        )

        async with db_context() as session:
            result = await session.execute(stmt)
            return [
                dict(
                    number=rule.number,
                    text=rule.text,
                )
                for rule in result.all()
            ]
