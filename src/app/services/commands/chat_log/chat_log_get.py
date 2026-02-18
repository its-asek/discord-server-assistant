from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time,
)

from sqlalchemy import select

from app.db import db_context
from app.models import (
    Channel,
    Message as MessageModel,
    User,
)
from app.services.common import ServiceBase


@dataclass
class ChatLogGetService(ServiceBase):
    server_id: str
    from_date: date
    to_date: date | None

    async def do(
        self,
    ):
        if self.to_date is None:
            stmt = (
                select(
                    MessageModel.id,
                    MessageModel.date_time,
                    Channel.name.label("channel_name"),
                    User.name.label("user_name"),
                    MessageModel.type,
                    MessageModel.text,
                )
                .join(User)
                .join(Channel)
                .where(MessageModel.server_id == self.server_id)
                .where(MessageModel.date_time >= self.from_date)
                .order_by(MessageModel.date_time.asc())
            )
        else:
            self.to_date = datetime.combine(self.to_date, time(23, 59, 59))
            stmt = (
                select(
                    MessageModel.id,
                    MessageModel.date_time,
                    Channel.name.label("channel_name"),
                    User.name.label("user_name"),
                    MessageModel.type,
                    MessageModel.text,
                )
                .join(User)
                .join(Channel)
                .where(MessageModel.server_id == self.server_id)
                .where(MessageModel.date_time >= self.from_date)
                .where(MessageModel.date_time <= self.to_date)
                .order_by(MessageModel.date_time.asc())
            )

        async with db_context() as session:
            result = await session.execute(stmt)
            messages_db = result.all()

            logs_dict = dict()

            for message in messages_db:
                logs_dict[message.id] = dict(
                    date=str(message.date_time),
                    channel=message.channel_name,
                    user=message.user_name,
                    message_type=message.type,
                    text=message.text,
                )
            return logs_dict
