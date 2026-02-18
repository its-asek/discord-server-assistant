from discord import Embed

from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.services.commands import ServerRuleListGetService


class GetServerRules(CommandBase):
    name = "server_rules"
    description = "Get server rules"
    permission = CommandPermission.ALL

    async def execute(
        self,
        message,
    ):
        server_rules = await ServerRuleListGetService(str(message.guild.id)).do()

        if len(server_rules) == 0:
            await message.channel.send("Server rules not found")
            return

        embed = Embed(title="Server Rules")

        for rule in server_rules:
            embed.add_field(
                name=rule["number"],
                value=rule["text"],
                inline=False,
            )

        await message.channel.send(embed=embed)
