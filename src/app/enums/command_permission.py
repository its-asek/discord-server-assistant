from enum import StrEnum


class CommandPermission(StrEnum):
    ALL = "ALL"
    ADMIN = "ADMIN"
    OWNER = "OWNER"
