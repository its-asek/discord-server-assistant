from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.services.commands import UserWarningNumberGetService


class GetMyWarnings(CommandBase):
    name = "warnings"
    description = "Get number of warnings"
    permission = CommandPermission.ALL

    async def execute(
        self,
        message,
    ):
        warnings_number = await UserWarningNumberGetService(
            str(message.guild.id),
            str(message.author.id),
        ).do()

        await message.channel.send(
            f"You have {warnings_number} {"warning" if warnings_number == 1 else "warnings"}"
        )
