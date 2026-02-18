from unittest.mock import (
    AsyncMock,
    MagicMock,
    patch,
)

import pytest

from app.services.commands import ServerRuleListGetService


def mock_db_context():
    mock_server_rules = [
        MagicMock(
            number=1,
            text="Don't spread hate",
        ),
        MagicMock(
            number=2,
            text="Don't spam",
        ),
    ]

    mock_result = MagicMock()
    mock_result.all = MagicMock(return_value=mock_server_rules)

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
        "app.services.commands.server_rule.server_rule_list_get.db_context",
        mock_db_context,
    ):
        result = await ServerRuleListGetService(
            server_id="1234567890",
        ).do()

        assert result[0] == dict(
            number=1,
            text="Don't spread hate",
        )
        assert result[1] == dict(
            number=2,
            text="Don't spam",
        )
