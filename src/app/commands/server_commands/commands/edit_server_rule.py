from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.services.commands import ServerRuleUpdateService


class EditServerRule(CommandBase):
    name = "edit_server_rule"
    description = (
        "Edits a rule from server rule list, arguments: rule_number, new rule text"
    )
    permission = CommandPermission.OWNER

    async def execute(
        self,
        message,
    ):
        if message.author.id != message.guild.owner_id:
            await message.channel.send("Only server owner can edit server rules!")
            return

        message_split = message.content.split()

        if len(message_split) < 3:
            await message.channel.send("You haven't entered a number of rule to edit")
            return

        try:
            rule_number = int(message_split[2])
        except ValueError:
            await message.channel.send(f"`{message_split[2]}` is not a number!")
            return

        new_rule = " ".join(message_split[3:])

        if await ServerRuleUpdateService(
            server_id=str(message.guild.id),
            rule_number=rule_number,
            text=new_rule,
        ).do():
            await message.channel.send(
                f"Rule number `{rule_number}` is successfully edited"
            )
        else:
            await message.channel.send(f"Rule with number `{rule_number}` doesn't exist")
