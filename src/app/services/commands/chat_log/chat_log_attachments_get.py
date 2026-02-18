from dataclasses import dataclass

from sqlalchemy import select

from app.db import db_context
from app.models import MessageAttachment
from app.services.common import ServiceBase


@dataclass
class ChatLogGetAttachmentsService(ServiceBase):
    message_id: str

    async def do(
        self,
    ):
        stmt = select(MessageAttachment.file_url).where(
            MessageAttachment.message_id == self.message_id
        )

        async with db_context() as session:
            attachments_db = await session.scalars(stmt)

            return [attachment for attachment in attachments_db]
