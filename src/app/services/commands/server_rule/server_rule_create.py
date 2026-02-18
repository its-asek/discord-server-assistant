from dataclasses import dataclass

from app.db import db_context
from app.models import ServerRule
from app.services.common import ServiceBase


@dataclass
class ServerRuleCreateService(ServiceBase):
    server_id: str
    rule_number: int
    text: str

    async def do(
        self,
    ):
        server_rule_db = ServerRule(
            server_id=self.server_id,
            number=self.rule_number,
            text=self.text,
        )

        async with db_context() as session:
            session.add(server_rule_db)
            await session.commit()

        return True
