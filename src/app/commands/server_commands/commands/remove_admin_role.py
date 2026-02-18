from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.services.commands import AdminRoleDeleteService


class RemoveAdminRole(CommandBase):
    name = "remove_admin_role"
    description = "Removes role admin permissions in bot commands, arguments: role name"
    permission = CommandPermission.OWNER

    async def execute(
        self,
        message,
    ):
        if message.author.id != message.guild.owner_id:
            await message.channel.send(
                "Only server owner can remove administration role!"
            )
            return

        message_split = message.content.split()

        if len(message_split) < 3:
            await message.channel.send("You haven't entered a role name")
            return

        role_name = message_split[2]

        role_id = None

        for role in message.guild.roles:
            if role.name == role_name:
                role_id = str(role.id)
                break

        if role_id is None:
            await message.channel.send(f"Role `{role_name}` doesn't exist")
            return

        if await AdminRoleDeleteService(str(role_id)).do():
            await message.channel.send(
                f"`{role_name}` is no longer an administration role"
            )
        else:
            await message.channel.send(f"`{role_name}` is not set as administration role")
