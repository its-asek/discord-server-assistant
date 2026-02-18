from abc import (
    ABC,
    abstractmethod,
)


class ServiceBase(ABC):
    @abstractmethod
    async def do(self):
        pass
