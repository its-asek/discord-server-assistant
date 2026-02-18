from datetime import datetime
from unittest.mock import (
    AsyncMock,
    MagicMock,
    patch,
)

import pytest

from app.services.commands import UserWarningListGetService


def mock_db_context():
    mock_warnings = [
        MagicMock(
            date_time=datetime(
                year=2024,
                month=3,
                day=3,
                hour=13,
                minute=23,
                second=33,
            ),
            type="SWEAR_BOT_WARNING",
        ),
        MagicMock(
            date_time=datetime(
                year=2024,
                month=2,
                day=2,
                hour=12,
                minute=22,
                second=32,
            ),
            type="CONTENT_ADMIN_WARNING",
        ),
        MagicMock(
            date_time=datetime(
                year=2024,
                month=1,
                day=1,
                hour=11,
                minute=21,
                second=31,
            ),
            type="SWEAR_ADMIN_WARNING",
        ),
    ]

    mock_result = MagicMock()
    mock_result.all = MagicMock(return_value=mock_warnings)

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
    with patch(
        "app.services.commands.user_warning.user_warning_list_get.db_context",
        mock_db_context,
    ):
        result = await UserWarningListGetService(
            server_id="1234567890",
            user_id="1234567891",
        ).do()

        assert result[0] == dict(
            number=1,
            date_time=datetime(
                year=2024,
                month=3,
                day=3,
                hour=13,
                minute=23,
                second=33,
            ),
            type="SWEAR_BOT_WARNING",
        )
        assert result[1] == dict(
            number=2,
            date_time=datetime(
                year=2024,
                month=2,
                day=2,
                hour=12,
                minute=22,
                second=32,
            ),
            type="CONTENT_ADMIN_WARNING",
        )
        assert result[2] == dict(
            number=3,
            date_time=datetime(
                year=2024,
                month=1,
                day=1,
                hour=11,
                minute=21,
                second=31,
            ),
            type="SWEAR_ADMIN_WARNING",
        )
