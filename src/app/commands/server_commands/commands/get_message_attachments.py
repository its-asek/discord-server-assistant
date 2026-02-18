import json
from io import BytesIO

from discord import File

from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.models import Administration
from app.services.commands import ChatLogGetAttachmentsService


class GetMessageAttachments(CommandBase):
    name = "get_message_attachments"
    description = "Get message attachments URL's, arguments: message_id"
    permission = CommandPermission.ADMIN

    async def execute(
        self,
        message,
    ):
        if not await Administration.check_if_user_is_admin(message):
            await message.channel.send("You are not authorized to use this command!")
            return

        message_split = message.content.split()

        if len(message_split) < 3:
            await message.channel.send(
                "You have to provide message_id of message you want attachments from"
            )
            return

        message_id = message_split[2]

        attachments_url_list = await ChatLogGetAttachmentsService(message_id).do()

        json_bytes = json.dumps(
            dict(url_list=attachments_url_list),
            ensure_ascii=False,
            indent=4,
        ).encode("utf-8")
        file_like = BytesIO(json_bytes)

        await message.author.send(
            "This is file with attachments URL you requested",
            file=File(
                file_like,
                filename=f"{message_id}-attachments-url.json",
            ),
        )
