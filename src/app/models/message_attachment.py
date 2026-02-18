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
from ..enums import MessageAttachmentType

if TYPE_CHECKING:
    from ..models import Message


class MessageAttachment(Base):
    __tablename__ = "message_attachment"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    message_id: Mapped[str] = mapped_column(ForeignKey("message.id"))
    type: Mapped[MessageAttachmentType]
    image_path: Mapped[str | None]
    file_url: Mapped[str]

    message = relationship("Message", back_populates="attachments")
