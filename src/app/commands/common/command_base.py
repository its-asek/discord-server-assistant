from abc import (
    ABC,
    abstractmethod,
)

from app.enums import CommandPermission


class CommandBase(ABC):
    name: str
    description: str
    permission: CommandPermission = CommandPermission.ALL

    @abstractmethod
    def execute(self, *args, **kwargs):
        pass
