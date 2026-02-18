from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.models import Administration


class UserKick(CommandBase):
    name = "kick"
    description = "Kick user from server, arguments: @user"
    permission = CommandPermission.ADMIN

    async def execute(
        self,
        message,
    ):
        if not await Administration.check_if_user_is_admin(message):
            await message.channel.send("You are not authorized to use this command!")
            return

        if len(message.content.split()) < 3:
            await message.channel.send("Mention an user to kick")
            return

        try:
            user_to_kick = message.mentions[0]
        except IndexError:
            await message.channel.send("Mention an user to kick")
            return

        try:
            await user_to_kick.kick()
        except Exception as e:
            await message.channel.send(f"Failed to kick `{user_to_kick}`")
