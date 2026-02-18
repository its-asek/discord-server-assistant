from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
import os
from uuid import uuid4

from discord import (
    Attachment,
    DMChannel,
    Message,
)
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import main_config
from app.db import db_context
from app.models import (
    Channel,
    Message as MessageModel,
    MessageAttachment,
    Server,
    User,
)
from app.services.common import ServiceBase
from app.enums import (
    MessageAttachmentType,
    MessageType,
)


@dataclass
class ChatLogCreateService(ServiceBase):
    message: Message

    async def do(
        self,
    ):
        async with db_context() as session:
            if isinstance(self.message.channel, DMChannel):
                if self.message.attachments:
                    print("DM file")
                    await self._create_dm_file_message(
                        self.message,
                        session,
                    )

                elif not self.message.attachments:
                    print("DM text")
                    await self._create_dm_text_message(
                        self.message,
                        session,
                    )

            else:
                if self.message.attachments:
                    print("Server file")
                    await self._create_server_file_message(
                        self.message,
                        session,
                    )

                elif not self.message.attachments:
                    print("Server text")
                    await self._create_server_text_message(
                        self.message,
                        session,
                    )

            await session.commit()

    async def _create_server(
        self,
        message: Message,
        session: AsyncSession,
    ):
        if await Server.check_if_exist(str(message.guild.id)):
            return

        server_db = Server(
            id=str(message.guild.id),
            name=message.guild.name,
        )
        session.add(server_db)
        await session.flush()

    async def _create_channel(
        self,
        message: Message,
        session: AsyncSession,
    ):
        if await Channel.check_if_exist(str(message.channel.id)):
            return

        channel_db = Channel(
            id=str(message.channel.id),
            server_id=str(message.channel.guild.id),
            name=message.channel.name,
        )
        session.add(channel_db)
        await session.flush()

    async def _create_user(
        self,
        message: Message,
        session: AsyncSession,
    ):
        if await User.check_if_exist(str(message.author.id)):
            return

        user_db = User(
            id=str(message.author.id),
            name=(
                message.author.global_name
                if message.author.global_name is not None
                else message.author.name
            ),
            bot=message.author.bot,
        )
        session.add(user_db)
        await session.flush()

    async def _download_image(
        self,
        image: Attachment,
    ) -> str:
        project_path = Path(__file__).parent.parent.parent.parent.parent.parent
        downloads_path = project_path / "downloads"
        os.makedirs(downloads_path, exist_ok=True)
        local_image_path = os.path.join(
            downloads_path, str(f"{uuid4()}-{image.filename}")
        )
        await image.save(local_image_path)

        return local_image_path

    async def _create_server_text_message(
        self,
        message: Message,
        session: AsyncSession,
    ):
        await self._create_user(message, session)
        await self._create_server(message, session)
        await self._create_channel(message, session)

        message_db = MessageModel(
            id=str(message.id),
            user_id=str(message.author.id),
            server_id=str(message.guild.id),
            channel_id=str(message.channel.id),
            type=MessageType.SERVER_TEXT_MESSAGE,
            text=message.content,
            date_time=datetime.now(),
        )
        session.add(message_db)
        await session.flush()

    async def _create_server_file_message(
        self,
        message: Message,
        session: AsyncSession,
    ):
        await self._create_user(message, session)
        await self._create_server(message, session)
        await self._create_channel(message, session)

        message_db = MessageModel(
            id=str(message.id),
            user_id=str(message.author.id),
            server_id=str(message.guild.id),
            channel_id=str(message.channel.id),
            type=MessageType.SERVER_ATTACHMENTS_MESSAGE,
            text=message.content,
            date_time=datetime.now(),
        )
        session.add(message_db)

        for attachment in message.attachments:

            if attachment.content_type.startswith("image"):
                local_file_path = None
                if main_config.DOWNLOAD_IMAGES:
                    local_file_path = await self._download_image(attachment)

                attachment_db = MessageAttachment(
                    id=uuid4(),
                    message_id=str(message.id),
                    type=MessageAttachmentType.IMAGE,
                    image_path=local_file_path,
                    file_url=attachment.url,
                )
            else:
                attachment_db = MessageAttachment(
                    id=uuid4(),
                    message_id=str(message.id),
                    type=MessageAttachmentType.FILE,
                    image_path=None,
                    file_url=attachment.url,
                )

            session.add(attachment_db)

            await session.flush()

    async def _create_dm_text_message(
        self,
        message: Message,
        session: AsyncSession,
    ):
        await self._create_user(message, session)

        message_db = MessageModel(
            id=str(message.id),
            user_id=str(message.author.id),
            server_id=None,
            channel_id=None,
            type=MessageType.DM_TEXT_MESSAGE,
            text=message.content,
            date_time=datetime.now(),
        )
        session.add(message_db)
        await session.flush()

    async def _create_dm_file_message(
        self,
        message: Message,
        session: AsyncSession,
    ):
        await self._create_user(message, session)

        message_db = MessageModel(
            id=str(message.id),
            user_id=str(message.author.id),
            server_id=None,
            channel_id=None,
            type=MessageType.DM_ATTACHMENTS_MESSAGE,
            text=message.content,
            date_time=datetime.now(),
        )
        session.add(message_db)

        for attachment in message.attachments:

            if attachment.content_type.startswith("image"):
                local_file_path = None
                if main_config.DOWNLOAD_IMAGES:
                    local_file_path = await self._download_image(attachment)

                attachment_db = MessageAttachment(
                    id=uuid4(),
                    message_id=str(message.id),
                    type=MessageAttachmentType.IMAGE,
                    image_path=local_file_path,
                    file_url=attachment.url,
                )
            else:
                attachment_db = MessageAttachment(
                    id=uuid4(),
                    message_id=str(message.id),
                    type=MessageAttachmentType.FILE,
                    image_path=None,
                    file_url=attachment.url,
                )

            session.add(attachment_db)

            await session.flush()
