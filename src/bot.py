import discord

from app.config import main_config
from app.commands import (
    DmCommandHandler,
    ServerCommandHandler,
)
from app.services import (
    BannedWordCheckService,
    ChatLogCreateService,
)


def run_discord_bot():
    intents = discord.Intents.all()
    client = discord.Client(intents=intents)

    @client.event
    async def on_ready():
        print("I'm ready")

    @client.event
    async def on_message(message):
        await ChatLogCreateService(message).do()

        # Ignoring self messages
        if message.author == client.user:
            return

        if isinstance(message.channel, discord.DMChannel):
            handler = DmCommandHandler()
            await handler.execute(message)
        else:
            await BannedWordCheckService(message).do()
            handler = ServerCommandHandler()
            await handler.execute(message)

    client.run(main_config.DISCORD_BOT_TOKEN)


run_discord_bot()
