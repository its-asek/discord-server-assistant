from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.services.commands import BannedWordDeleteService


class RemoveBannedWord(CommandBase):
    name = "remove_banned_word"
    description = "Remove word from banned words list, arguments: word to remove"
    permission = CommandPermission.OWNER

    async def execute(
        self,
        message,
    ):
        if message.author.id != message.guild.owner_id:
            await message.channel.send("Only server owner can remove banned words!")
            return

        message_split = message.content.split()

        if len(message_split) < 3:
            await message.channel.send(
                "You haven't entered a banned word to remove from list"
            )
            return

        banned_word = message_split[2]

        if await BannedWordDeleteService(
            server_id=str(message.guild.id),
            banned_word=banned_word,
        ).do():
            await message.channel.send(f"`{banned_word}` is no longer a banned word")
        else:
            await message.channel.send(f"`{banned_word}` is not set as banned word")
