from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    ForeignKey,
    String,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from .base import Base
from ..enums import MessageType


if TYPE_CHECKING:
    from ..models import (
        Channel,
        User,
        Server,
        MessageAttachment,
    )


class Message(Base):
    __tablename__ = "message"
    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
    )
    user_id: Mapped[str] = mapped_column(ForeignKey("user.id"))
    server_id: Mapped[str | None] = mapped_column(
        ForeignKey("server.id"),
        nullable=True,
    )
    channel_id: Mapped[str | None] = mapped_column(
        ForeignKey("channel.id"),
        nullable=True,
    )
    type: Mapped[MessageType]
    text: Mapped[str | None]
    date_time: Mapped[datetime]

    attachments = relationship("MessageAttachment", back_populates="message")
    user: Mapped["User"] = relationship()
    server: Mapped["Server"] = relationship()
    channel: Mapped["Channel"] = relationship()
