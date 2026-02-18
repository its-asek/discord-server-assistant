from dataclasses import dataclass

from sqlalchemy import select

from app.db import db_context
from app.models import ServerRule
from app.services.common import ServiceBase


@dataclass
class ServerRuleDeleteService(ServiceBase):
    server_id: str
    rule_number: int

    async def do(
        self,
    ):
        stmt = (
            select(ServerRule)
            .where(ServerRule.server_id == self.server_id)
            .where(ServerRule.number == self.rule_number)
        )

        async with db_context() as session:
            server_rule_db = await session.scalar(stmt)

            if server_rule_db is None:
                return False

            await session.delete(server_rule_db)
            await session.commit()

        return True
