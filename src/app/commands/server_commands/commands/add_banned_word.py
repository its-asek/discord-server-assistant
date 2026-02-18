from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.models import BannedWord
from app.services.commands import BannedWordCreateService


class AddBannedWord(CommandBase):
    name = "add_banned_word"
    description = "Adds a word to banned words list, arguments: banned_word"
    permission = CommandPermission.OWNER

    async def execute(
        self,
        message,
    ):
        if message.author.id != message.guild.owner_id:
            await message.channel.send("Only server owner can add banned words!")
            return

        message_split = message.content.split()

        if len(message_split) < 3:
            await message.channel.send("You haven't entered a word to ban")
            return

        banned_word = message_split[2]

        if await BannedWord.check_if_exist(
            server_id=str(message.guild.id),
            word=banned_word,
        ):
            await message.channel.send(f"`{banned_word}` is already added as banned word")
            return

        if await BannedWordCreateService(
            server_id=str(message.guild.id),
            banned_word=banned_word,
        ).do():
            await message.channel.send(f"`{banned_word}` is a banned word from now")
