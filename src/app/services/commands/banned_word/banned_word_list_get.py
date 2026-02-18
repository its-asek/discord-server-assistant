from dataclasses import dataclass

from sqlalchemy import select

from app.db import db_context
from app.models import BannedWord
from app.services.common import ServiceBase


@dataclass
class BannedWordListGetService(ServiceBase):
    server_id: str

    async def do(
        self,
    ):
        stmt = (
            select(BannedWord.word)
            .where(BannedWord.server_id == self.server_id)
            .order_by(BannedWord.word.asc())
        )

        async with db_context() as session:
            banned_words_db = await session.scalars(stmt)

        return [banned_word for banned_word in banned_words_db]
