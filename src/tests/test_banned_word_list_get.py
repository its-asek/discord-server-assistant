from unittest.mock import (
    AsyncMock,
    patch,
)

import pytest

from app.services.commands import BannedWordListGetService


def mock_db_context():
    mock_banned_words = ["swear_1", "swear_2", "swear_3"]
    mock_scalars = AsyncMock(return_value=mock_banned_words)
    mock_session = AsyncMock()
    mock_session.scalars = mock_scalars

    class MockSessionManager:
        async def __aenter__(self):
            return mock_session

        async def __aexit__(self, exc_type, exc, tb):
            pass

    return MockSessionManager()


@pytest.mark.asyncio
async def test_banned_words_list_get_service():
    server_id = "1234567890"

    with patch(
        "app.services.commands.banned_word.banned_word_list_get.db_context",
        mock_db_context,
    ):
        result = await BannedWordListGetService(server_id).do()

        assert result == ["swear_1", "swear_2", "swear_3"]
