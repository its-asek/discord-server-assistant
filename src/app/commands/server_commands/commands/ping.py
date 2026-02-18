from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission


class Ping(CommandBase):
    name = "ping"
    description = "Ping command"
    permission = CommandPermission.ALL

    async def execute(
        self,
        message,
    ):
        await message.channel.send("Pong")
