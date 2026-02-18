from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.models import Administration
from app.services.commands import AdminRoleCreateService


class AddAdminRole(CommandBase):
    name = "add_admin_role"
    description = "Add role admin permissions in bot commands, arguments: role name"
    permission = CommandPermission.OWNER

    async def execute(
        self,
        message,
    ):
        if message.author.id != message.guild.owner_id:
            await message.channel.send("Only server owner can set administration role!")
            return

        message_split = message.content.split()

        if len(message_split) < 3:
            await message.channel.send("You haven't entered a role name")
            return

        role_name = message_split[2]

        role_id = None
        for role in message.guild.roles:
            if role.name == role_name:
                role_id = role.id
                break

        if role_id is None:
            await message.channel.send(f"Role `{role_name}` doesn't exist")
            return

        if await Administration.check_if_exist(str(role_id)):
            await message.channel.send(
                f"`{role_name}` is already set as administration role"
            )
            return

        if await AdminRoleCreateService(
            server_id=str(message.guild.id),
            role_id=str(role_id),
            role_name=role_name,
        ).do():
            await message.channel.send(f"`{role_name}` is now administration role")
