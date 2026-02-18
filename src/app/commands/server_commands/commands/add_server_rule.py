from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.models.server_rule import ServerRule
from app.services.commands import ServerRuleCreateService


class AddServerRule(CommandBase):
    name = "add_server_rule"
    description = "Adds a rule to server rule list, arguments: rule_number, rule text"
    permission = CommandPermission.OWNER

    async def execute(
        self,
        message,
    ):
        if message.author.id != message.guild.owner_id:
            await message.channel.send("Only server owner can add server rules!")
            return

        message_split = message.content.split()

        if len(message_split) < 4:
            await message.channel.send("You haven't entered a rule to add")
            return

        try:
            rule_number = int(message_split[2])
        except ValueError:
            await message.channel.send(f"`{message_split[2]}` is not a number!")
            return

        rule = " ".join(message_split[3:])

        if await ServerRule.check_if_exist(
            server_id=str(message.guild.id),
            number=int(rule_number),
        ):
            await message.channel.send(
                f"Rule with number `{rule_number}` is already added"
            )
            return

        if await ServerRuleCreateService(
            server_id=str(message.guild.id),
            rule_number=rule_number,
            text=rule,
        ).do():
            await message.channel.send(
                f"Rule with number `{rule_number}` is successfully added"
            )
