from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.models import Administration


class MessageErase(CommandBase):
    name = "erase"
    description = (
        "Remove messages from channel, arguments: number of messages to delete (optional)"
    )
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
            await message.channel.purge(limit=2)
            return

        try:
            number_of_messages = int(message_split[2])
        except ValueError:
            await message.channel.send(f"`{message_split[2]}` is not a number!")
            return

        if number_of_messages > 90:
            await message.channel.purge(limit=1)
            for i in range(int(number_of_messages / 90)):
                await message.channel.purge(limit=90)
            await message.channel.purge(limit=int(number_of_messages % 90))
            return

        await message.channel.purge(limit=number_of_messages + 1)
