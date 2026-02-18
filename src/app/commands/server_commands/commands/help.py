from discord import Embed

from app.commands.common.command_base import CommandBase
from app.commands.server_commands import commands
from app.enums import CommandPermission


class Help(CommandBase):
    name = "help"
    description = "Shows available commands, arguments: (admin, owner) (optional)"
    permission = CommandPermission.ALL

    async def execute(
        self,
        message,
    ):
        message_split = message.content.split()

        commands_list = {}

        for attr_name in dir(commands):
            attr = getattr(commands, attr_name)
            if isinstance(attr, type) and attr is not CommandBase:
                if attr.name in commands_list:
                    raise ValueError(f"Duplicate command name: {attr.name}")

                if len(message_split) == 3 and message_split[2] == "admin":
                    if attr.permission == CommandPermission.ADMIN:
                        commands_list[attr.name] = attr.description
                elif len(message_split) == 3 and message_split[2] == "owner":
                    if attr.permission == CommandPermission.OWNER:
                        commands_list[attr.name] = attr.description
                else:
                    if attr.permission == CommandPermission.ALL:
                        commands_list[attr.name] = attr.description

        help_type = ""
        if len(message_split) == 3:
            match message_split[2]:
                case "admin":
                    help_type = "Admin "
                case "owner":
                    help_type = "Owner "
                case _:
                    help_type = ""

        embed = Embed(title=f"{help_type}Commands")

        for command_name, command_description in commands_list.items():
            embed.add_field(
                name=command_name,
                value=command_description,
                inline=True,
            )

        await message.channel.send(embed=embed)
