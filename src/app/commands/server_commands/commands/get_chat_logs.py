from datetime import datetime
import json
from io import BytesIO

from discord import (
    File,
    Message,
)

from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.models import Administration
from app.services.commands import ChatLogGetService


class GetChatLogs(CommandBase):
    name = "get_chat_logs"
    description = "Get chat logs, arguments: from_date dd.mm.yyyy, to_date (optional)"
    permission = CommandPermission.ADMIN

    async def execute(
        self,
        message,
    ):
        if not await Administration.check_if_user_is_admin(message):
            await message.channel.send("You are not authorized to use this command!")
            return

        if len(message.content.split()) < 3:
            await message.channel.send(
                "You have to provide date from which you want to get chat logs"
            )
            return

        message_split = message.content.split()

        from_date = await self._string_to_date(message_split[2], message)
        to_date = None

        if len(message_split) == 4:
            to_date = await self._string_to_date(message_split[3], message)

            if from_date > to_date:
                await message.channel.send("`From date` must be earlier that `to date`!")
                return

        logs = await ChatLogGetService(
            server_id=str(message.guild.id),
            from_date=from_date,
            to_date=to_date,
        ).do()

        json_bytes = json.dumps(logs, ensure_ascii=False, indent=4).encode("utf-8")
        file_like = BytesIO(json_bytes)

        await message.author.send(
            "This is file with logs you requested",
            file=File(
                file_like,
                filename=f"{message.guild.name}-chat-logs.json",
            ),
        )

    async def _string_to_date(
        self,
        date_string: str,
        message: Message,
    ):
        date_format = "%d.%m.%Y"
        try:
            date = datetime.strptime(date_string, date_format).date()
        except ValueError as e:
            await message.channel.send(f"`{date_string}` is not a valid date!")
            return

        return date
