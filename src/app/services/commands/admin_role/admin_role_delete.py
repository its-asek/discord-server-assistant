from dataclasses import dataclass

from sqlalchemy import select

from app.db import db_context
from app.models import Administration
from app.services.common import ServiceBase


@dataclass
class AdminRoleDeleteService(ServiceBase):
    role_id: str

    async def do(
        self,
    ):
        stmt = select(Administration).where(Administration.id == self.role_id)

        async with db_context() as session:
            admin_role_db = await session.scalar(stmt)

            if admin_role_db is None:
                return False

            await session.delete(admin_role_db)
            await session.commit()

        return True
