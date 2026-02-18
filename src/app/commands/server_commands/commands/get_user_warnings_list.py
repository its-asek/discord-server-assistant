from discord import Embed

from app.commands.common.command_base import CommandBase
from app.enums import CommandPermission
from app.models import Administration
from app.services.commands import UserWarningListGetService


class GetUserWarningsList(CommandBase):
    name = "user_warnings_list"
    description = "Get list of user warnings, arguments: @user"
    permission = CommandPermission.ADMIN

    async def execute(
        self,
        message,
    ):
        if not await Administration.check_if_user_is_admin(message):
            await message.channel.send("You are not authorized to use this command!")
            return

        if len(message.content.split()) < 3:
            await message.channel.send("You haven't mentioned an user")
            return

        try:
            user = message.mentions[0]
        except IndexError:
            await message.channel.send("You haven't mentioned an user")
            return

        warnings_list = await UserWarningListGetService(
            str(message.guild.id),
            str(user.id),
        ).do()

        if len(warnings_list) == 0:
            await message.channel.send(f"`{user.name}` has 0 warnings")
            return

        embed = Embed(title=f"`{user.name}` warnings list")

        for warning in warnings_list:
            embed.add_field(
                name=f"{warning["number"]}. {warning["date_time"]}",
                value=warning["type"],
                inline=False,
            )

        await message.channel.send(embed=embed)
