from datetime import datetime
import uuid
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from .base import Base
from ..enums import WarningType


if TYPE_CHECKING:
    from ..models import (
        User,
        Server,
        Message,
    )


class UserWarning(Base):
    __tablename__ = "user_warning"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    user_id: Mapped[str] = mapped_column(ForeignKey("user.id"))
    server_id: Mapped[str | None] = mapped_column(
        ForeignKey("server.id"),
        nullable=True,
    )
    message_id: Mapped[str | None] = mapped_column(
        ForeignKey("message.id"),
        nullable=True,
    )
    type: Mapped[WarningType]
    date_time: Mapped[datetime]

    user: Mapped["User"] = relationship()
    server: Mapped["Server"] = relationship()
    message: Mapped["Message"] = relationship()
