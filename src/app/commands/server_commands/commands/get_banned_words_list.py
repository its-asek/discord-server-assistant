from discord import Embed

from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.services.commands import BannedWordListGetService


class GetBannedWordsList(CommandBase):
    name = "banned_words"
    description = "Get banned words list"
    permission = CommandPermission.ALL

    async def execute(
        self,
        message,
    ):
        banned_words_list = await BannedWordListGetService(str(message.guild.id)).do()

        if len(banned_words_list) == 0:
            await message.channel.send("There are no banned words")
            return

        embed = Embed(title="Banned Words List")

        for banned_word in banned_words_list:
            embed.add_field(
                name=banned_word,
                value="",
                inline=False,
            )

        await message.channel.send(embed=embed)
