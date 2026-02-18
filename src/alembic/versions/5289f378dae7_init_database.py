"""Init Database

Revision ID: 5289f378dae7
Revises: 
Create Date: 2024-12-27 20:40:34.577343

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "5289f378dae7"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "server",
        sa.Column(
            "id",
            sa.String(),
            nullable=False,
        ),
        sa.Column(
            "name",
            sa.String(),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint(
            "id",
            name=op.f("pk_server"),
        ),
    )

    op.create_table(
        "user",
        sa.Column(
            "id",
            sa.String(),
            nullable=False,
        ),
        sa.Column(
            "name",
            sa.String(),
            nullable=False,
        ),
        sa.Column(
            "bot",
            sa.Boolean(),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint(
            "id",
            name=op.f("pk_user"),
        ),
    )

    op.create_table(
        "administration",
        sa.Column(
            "id",
            sa.String(),
            nullable=False,
        ),
        sa.Column(
            "server_id",
            sa.String(),
            nullable=False,
        ),
        sa.Column(
            "role_name",
            sa.String(),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["server_id"],
            ["server.id"],
            name=op.f(
                "fk_administration_server_id_server",
            ),
        ),
        sa.PrimaryKeyConstraint(
            "id",
            name=op.f("pk_administration"),
        ),
    )

    op.create_table(
        "banned_word",
        sa.Column(
            "id",
            sa.UUID(),
            nullable=False,
        ),
        sa.Column(
            "server_id",
            sa.String(),
            nullable=True,
        ),
        sa.Column(
            "word",
            sa.String(),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["server_id"],
            ["server.id"],
            name=op.f("fk_banned_word_server_id_server"),
        ),
        sa.PrimaryKeyConstraint(
            "id",
            name=op.f("pk_banned_word"),
        ),
    )

    op.create_table(
        "channel",
        sa.Column(
            "id",
            sa.String(),
            nullable=False,
        ),
        sa.Column(
            "server_id",
            sa.String(),
            nullable=False,
        ),
        sa.Column(
            "name",
            sa.String(),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["server_id"],
            ["server.id"],
            name=op.f("fk_channel_server_id_server"),
        ),
        sa.PrimaryKeyConstraint(
            "id",
            name=op.f("pk_channel"),
        ),
    )

    op.create_table(
        "server_rule",
        sa.Column(
            "id",
            sa.UUID(),
            nullable=False,
        ),
        sa.Column(
            "server_id",
            sa.String(),
            nullable=True,
        ),
        sa.Column(
            "number",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "text",
            sa.String(),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["server_id"],
            ["server.id"],
            name=op.f("fk_server_rule_server_id_server"),
        ),
        sa.PrimaryKeyConstraint(
            "id",
            name=op.f("pk_server_rule"),
        ),
    )

    op.create_table(
        "message",
        sa.Column(
            "id",
            sa.String(),
            nullable=False,
        ),
        sa.Column(
            "user_id",
            sa.String(),
            nullable=False,
        ),
        sa.Column(
            "server_id",
            sa.String(),
            nullable=True,
        ),
        sa.Column(
            "channel_id",
            sa.String(),
            nullable=True,
        ),
        sa.Column(
            "type",
            sa.Enum(
                "DM_TEXT_MESSAGE",
                "DM_ATTACHMENTS_MESSAGE",
                "SERVER_TEXT_MESSAGE",
                "SERVER_ATTACHMENTS_MESSAGE",
                name="messagetype",
            ),
            nullable=False,
        ),
        sa.Column(
            "text",
            sa.String(),
            nullable=True,
        ),
        sa.Column(
            "date_time",
            sa.DateTime(),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["channel_id"],
            ["channel.id"],
            name=op.f("fk_message_channel_id_channel"),
        ),
        sa.ForeignKeyConstraint(
            ["server_id"],
            ["server.id"],
            name=op.f("fk_message_server_id_server"),
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["user.id"],
            name=op.f("fk_message_user_id_user"),
        ),
        sa.PrimaryKeyConstraint(
            "id",
            name=op.f("pk_message"),
        ),
    )

    op.create_table(
        "message_attachment",
        sa.Column(
            "id",
            sa.UUID(),
            nullable=False,
        ),
        sa.Column(
            "message_id",
            sa.String(),
            nullable=False,
        ),
        sa.Column(
            "type",
            sa.Enum("IMAGE", "FILE", name="messageattachmenttype"),
            nullable=False,
        ),
        sa.Column(
            "image_path",
            sa.String(),
            nullable=True,
        ),
        sa.Column(
            "file_url",
            sa.String(),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["message_id"],
            ["message.id"],
            name=op.f("fk_message_attachment_message_id_message"),
        ),
        sa.PrimaryKeyConstraint(
            "id",
            name=op.f("pk_message_attachment"),
        ),
    )

    op.create_table(
        "user_warning",
        sa.Column(
            "id",
            sa.UUID(),
            nullable=False,
        ),
        sa.Column(
            "user_id",
            sa.String(),
            nullable=False,
        ),
        sa.Column(
            "server_id",
            sa.String(),
            nullable=True,
        ),
        sa.Column(
            "message_id",
            sa.String(),
            nullable=True,
        ),
        sa.Column(
            "type",
            sa.Enum(
                "SWEAR_BOT_WARNING",
                "SWEAR_ADMIN_WARNING",
                "CONTENT_ADMIN_WARNING",
                name="warningtype",
            ),
            nullable=False,
        ),
        sa.Column(
            "date_time",
            sa.DateTime(),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["message_id"],
            ["message.id"],
            name=op.f("fk_user_warning_message_id_message"),
        ),
        sa.ForeignKeyConstraint(
            ["server_id"],
            ["server.id"],
            name=op.f("fk_user_warning_server_id_server"),
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["user.id"],
            name=op.f("fk_user_warning_user_id_user"),
        ),
        sa.PrimaryKeyConstraint(
            "id",
            name=op.f("pk_user_warning"),
        ),
    )


def downgrade() -> None:
    op.drop_table("user_warning")
    op.drop_table("message_attachment")
    op.drop_table("message")
    op.drop_table("server_rule")
    op.drop_table("channel")
    op.drop_table("banned_word")
    op.drop_table("administration")
    op.drop_table("user")
    op.drop_table("server")

    op.execute("DROP TYPE messagetype;")
    op.execute("DROP TYPE messageattachmenttype;")
    op.execute("DROP TYPE warningtype;")
