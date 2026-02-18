from dataclasses import dataclass

from sqlalchemy import select

from app.db import db_context
from app.models import BannedWord
from app.services.common import ServiceBase


@dataclass
class BannedWordDeleteService(ServiceBase):
    server_id: str
    banned_word: str

    async def do(
        self,
    ):
        stmt = (
            select(BannedWord)
            .where(BannedWord.server_id == self.server_id)
            .where(BannedWord.word == self.banned_word)
        )

        async with db_context() as session:
            banned_word_db = await session.scalar(stmt)

            if banned_word_db is None:
                return False

            await session.delete(banned_word_db)
            await session.commit()

        return True
