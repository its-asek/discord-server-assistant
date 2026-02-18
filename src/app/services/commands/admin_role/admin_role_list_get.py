from dataclasses import dataclass

from sqlalchemy import select

from app.db import db_context
from app.models import Administration
from app.services.common import ServiceBase


@dataclass
class AdminRoleListGetService(ServiceBase):
    server_id: str

    async def do(
        self,
    ):
        stmt = (
            select(Administration.role_name)
            .where(Administration.server_id == self.server_id)
            .order_by(Administration.role_name.asc())
        )

        async with db_context() as session:
            return [role for role in await session.scalars(stmt)]
