from datetime import (
    date,
    datetime,
)
from unittest.mock import (
    AsyncMock,
    MagicMock,
    patch,
)

import pytest

from app.services.commands import ChatLogGetService


def mock_db_context():
    mock_messages = [
        MagicMock(
            id="1234567891",
            date_time=datetime(
                year=2024,
                month=1,
                day=1,
                hour=11,
                minute=59,
                second=59,
            ),
            channel_name="general",
            user_name="User 1",
            type="SERVER_TEXT_MESSAGE",
            text="Show your cat",
        ),
        MagicMock(
            id="1234567892",
            date_time=datetime(
                year=2024,
                month=1,
                day=1,
                hour=12,
                minute=0,
                second=5,
            ),
            channel_name="general",
            user_name="User 2",
            type="SERVER_ATTACHMENTS_MESSAGE",
            text="That's my kitty",
        ),
    ]

    mock_result = MagicMock()
    mock_result.all = MagicMock(return_value=mock_messages)

    mock_session = AsyncMock()
    mock_session.execute = AsyncMock(return_value=mock_result)

    class MockSessionManager:
        async def __aenter__(self):
            return mock_session

        async def __aexit__(self, exc_type, exc, tb):
            pass

    return MockSessionManager()


@pytest.mark.asyncio
async def test_banned_words_list_get_service():
    mock_message = MagicMock()
    mock_message.guild.id = 1234567890

    with patch(
        "app.services.commands.chat_log.chat_log_get.db_context",
        mock_db_context,
    ):
        result = await ChatLogGetService(
            server_id="1234567890",
            from_date=date(day=1, month=1, year=2024),
            to_date=None,
        ).do()

        assert result["1234567891"] == dict(
            date=str(
                datetime(
                    year=2024,
                    month=1,
                    day=1,
                    hour=11,
                    minute=59,
                    second=59,
                )
            ),
            channel="general",
            user="User 1",
            message_type="SERVER_TEXT_MESSAGE",
            text="Show your cat",
        )

        assert result["1234567892"] == dict(
            date=str(
                datetime(
                    year=2024,
                    month=1,
                    day=1,
                    hour=12,
                    minute=0,
                    second=5,
                )
            ),
            channel="general",
            user="User 2",
            message_type="SERVER_ATTACHMENTS_MESSAGE",
            text="That's my kitty",
        )
