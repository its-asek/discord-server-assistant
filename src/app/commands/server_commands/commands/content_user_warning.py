from app.commands.common.command_base import CommandBase
from app.enums import (
    CommandPermission,
    WarningType,
)
from app.models import (
    Administration,
    User,
)
from app.services.commands import (
    UserCreateService,
    UserWarningCreateService,
    UserWarningNumberGetService,
)


class ContentUserWarning(CommandBase):
    name = "content_warning"
    description = (
        "Give user warning for posted content, arguments: @user, message_id (optional)"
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
            message.channel.send("Mention an user to warn")
            return

        try:
            user = message.mentions[0]
        except IndexError:
            await message.channel.send("Mention an user to warn")
            return

        if not await User.check_if_exist(str(user.id)):
            if not await UserCreateService(
                user_id=str(user.id),
                name=(user.global_name if user.global_name is not None else user.name),
                bot=user.bot,
            ).do():
                return

        message_id = None
        if len(message_split) == 4:
            message_id = message_split[3]

        if await UserWarningCreateService(
            server_id=str(message.guild.id),
            user_id=str(user.id),
            type=WarningType.CONTENT_ADMIN_WARNING,
            message_id=message_id,
        ).do():
            warnings_number = await UserWarningNumberGetService(
                server_id=str(message.guild.id),
                user_id=str(user.id),
            ).do()

            if warnings_number < 5:
                await message.channel.send(
                    f"`{user.name}` now have {warnings_number} warning(s)"
                )

            if 4 < warnings_number < 10:
                await message.channel.send(
                    f"`{user.name}` you got your {warnings_number}th warning, {10 - warnings_number} more and you will be kicked from this server!"
                )

            if warnings_number > 10:
                await user.kick()
        else:
            await message.channel.send("Something went wrong with adding warning!")
