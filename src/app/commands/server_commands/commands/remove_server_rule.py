from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.services.commands import ServerRuleDeleteService


class RemoveServerRule(CommandBase):
    name = "remove_server_rule"
    description = "Removes a rule from server rule list, arguments: rule_number"
    permission = CommandPermission.OWNER

    async def execute(
        self,
        message,
    ):
        if message.author.id != message.guild.owner_id:
            await message.channel.send("Only server owner can remove server rules!")
            return

        message_split = message.content.split()

        if len(message_split) < 3:
            await message.channel.send("You haven't entered a number of rule to delete")
            return

        try:
            rule_number = int(message_split[2])
        except ValueError:
            await message.channel.send(f"`{message_split[2]}` is not a number!")
            return

        if await ServerRuleDeleteService(
            server_id=str(message.guild.id),
            rule_number=rule_number,
        ).do():
            await message.channel.send(
                f"Rule number `{rule_number}` is successfully removed"
            )
        else:
            await message.channel.send(f"Rule with number `{rule_number}` doesn't exist")
