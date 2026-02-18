from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.models import Administration
from app.services.commands import UserWarningNumberGetService


class GetUserWarnings(CommandBase):
    name = "user_warnings"
    description = "Get user warnings number, arguments: @user"
    permission = CommandPermission.ADMIN

    async def execute(
        self,
        message,
    ):
        if not await Administration.check_if_user_is_admin(message):
            await message.channel.send("You are not authorized to use this command!")
            return

        if len(message.content.split()) < 3:
            await message.channel.send("You haven't mentioned an user")
            return

        try:
            user = message.mentions[0]
        except IndexError:
            await message.channel.send("You haven't mentioned an user")
            return

        warnings_number = await UserWarningNumberGetService(
            str(message.guild.id),
            str(user.id),
        ).do()

        await message.channel.send(
            f"`{user.name}` has {warnings_number} {"warning" if warnings_number == 1 else "warnings"}"
        )
