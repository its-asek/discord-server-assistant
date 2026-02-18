from dataclasses import dataclass

from app.db import db_context
from app.models import BannedWord
from app.services.common import ServiceBase


@dataclass
class BannedWordCreateService(ServiceBase):
    server_id: str
    banned_word: str

    async def do(
        self,
    ):
        banned_word_db = BannedWord(
            server_id=self.server_id,
            word=self.banned_word,
        )

        async with db_context() as session:
            session.add(banned_word_db)
            await session.commit()

        return True
