from dataclasses import dataclass
from datetime import datetime

from discord import (
    Message,
    User,
)
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import db_context
from app.models import (
    BannedWord,
    UserWarning,
)
from app.services.common import ServiceBase
from app.enums import WarningType


@dataclass
class BannedWordCheckService(ServiceBase):
    message: Message

    async def do(
        self,
    ):
        if self.message.author.id == self.message.guild.owner_id:
            return

        user = self.message.author

        message_split = self.message.content.split()

        async with db_context() as session:
            banned_words = await self._get_banned_words_list(
                str(self.message.guild.id), session
            )

            for message_word in message_split:
                if message_word in banned_words:
                    await self._give_user_warning(
                        user,
                        session,
                    )
                    await session.close()
                    return

    async def _get_user_warning_number(
        self,
        user: User,
        server_id: str,
        session: AsyncSession,
    ):
        stmt = (
            select(UserWarning.id)
            .where(UserWarning.server_id == server_id)
            .where(UserWarning.user_id == str(user.id))
        )

        result = await session.execute(stmt)
        warnings = result.all()

        return len(warnings)

    async def _give_user_warning(
        self,
        user: User,
        session: AsyncSession,
    ):
        user_warning_db = UserWarning(
            user_id=str(self.message.author.id),
            server_id=str(self.message.guild.id),
            message_id=str(self.message.id),
            type=WarningType.SWEAR_BOT_WARNING,
            date_time=datetime.now(),
        )

        session.add(user_warning_db)
        await session.commit()

        warnings_number = await self._get_user_warning_number(
            user,
            str(self.message.guild.id),
            session,
        )

        if warnings_number < 5:
            await self.message.channel.send(
                f"`{user.name}` used banned word, now have {warnings_number} warning(s)"
            )

        if 4 < warnings_number < 10:
            await self.message.channel.send(
                f"`{user.name}` used banned word, you got your {warnings_number}th warning, {10 - warnings_number} more and you will be kicked from this server!"
            )

        if warnings_number > 10:
            user_to_kick = await self.message.guild.fetch_member(self.message.author.id)
            await user_to_kick.kick()

    async def _get_banned_words_list(
        self,
        server_id: str,
        session: AsyncSession,
    ):
        stmt = (
            select(BannedWord.word)
            .where(BannedWord.server_id == server_id)
            .order_by(BannedWord.word.asc())
        )

        banned_words_db = await session.scalars(stmt)

        return [banned_word for banned_word in banned_words_db]
