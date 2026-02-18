from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.models import Administration
from app.services.commands import UserWarningDeleteService


class RemoveUserWarning(CommandBase):
    name = "remove_warning"
    description = (
        "Remove user warning, arguments: @user, warning number from list (optional)"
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
            await message.channel.send("You haven't mentioned an user")
            return

        try:
            user = message.mentions[0]
        except IndexError:
            await message.channel.send("You haven't mentioned an user")
            return
        warning_number = 1

        if len(message_split) == 4:
            warning_number = message_split[3]

        if await UserWarningDeleteService(
            str(message.guild.id),
            str(user.id),
            int(warning_number) - 1,
        ).do():
            await message.channel.send("Warning removed successfully")
        else:
            await message.channel.send("There is no user warning to delete!")
