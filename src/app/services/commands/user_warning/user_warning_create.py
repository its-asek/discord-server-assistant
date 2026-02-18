from dataclasses import dataclass
from datetime import datetime

from app.db import db_context
from app.enums import WarningType
from app.models import UserWarning
from app.services.common import ServiceBase


@dataclass
class UserWarningCreateService(ServiceBase):
    server_id: str
    user_id: str
    type: WarningType
    message_id: str | None

    async def do(
        self,
    ):
        user_warning_db = UserWarning(
            user_id=self.user_id,
            server_id=self.server_id,
            message_id=self.message_id,
            type=self.type,
            date_time=datetime.now(),
        )

        async with db_context() as session:
            session.add(user_warning_db)
            await session.commit()

        return True
