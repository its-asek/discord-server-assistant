from unittest.mock import (
    AsyncMock,
    patch,
)

import pytest

from app.services.commands import AdminRoleListGetService


def mock_db_context():
    mock_roles = ["admin", "mod"]
    mock_scalars = AsyncMock(return_value=mock_roles)
    mock_session = AsyncMock()
    mock_session.scalars = mock_scalars

    class MockSessionManager:
        async def __aenter__(self):
            return mock_session

        async def __aexit__(self, exc_type, exc, tb):
            pass

    return MockSessionManager()


@pytest.mark.asyncio
async def test_admin_role_list_get_service():
    server_id = "1234567890"

    with patch(
        "app.services.commands.admin_role.admin_role_list_get.db_context",
        mock_db_context,
    ):
        result = await AdminRoleListGetService(server_id).do()

        assert result == ["admin", "mod"]
