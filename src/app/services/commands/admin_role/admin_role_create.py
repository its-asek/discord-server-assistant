from dataclasses import dataclass

from app.db import db_context
from app.models import Administration
from app.services.common import ServiceBase


@dataclass
class AdminRoleCreateService(ServiceBase):
    server_id: str
    role_id: str
    role_name: str

    async def do(
        self,
    ):
        administration_db = Administration(
            id=self.role_id,
            server_id=self.server_id,
            role_name=self.role_name,
        )

        async with db_context() as session:
            session.add(administration_db)
            await session.commit()

        return True
