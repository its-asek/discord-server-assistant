from discord import Embed

from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.services.commands import AdminRoleListGetService


class GetAdminRolesList(CommandBase):
    name = "get_admin_roles"
    description = "Get admin roles list"
    permission = CommandPermission.OWNER

    async def execute(
        self,
        message,
    ):
        if message.author.id != message.guild.owner_id:
            await message.channel.send("Only server owner can use this command!")
            return

        role_names_list = await AdminRoleListGetService(str(message.guild.id)).do()

        if len(role_names_list) == 0:
            await message.channel.send("There are no admin roles on this server")
            return

        embed = Embed(title="Admin Roles List")

        for role_name in role_names_list:
            embed.add_field(
                name=role_name,
                value="",
                inline=False,
            )

        await message.channel.send(embed=embed)
