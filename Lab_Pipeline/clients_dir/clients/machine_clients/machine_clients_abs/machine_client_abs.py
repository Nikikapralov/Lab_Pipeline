from typing import TYPE_CHECKING

if TYPE_CHECKING:
    pass

from abc import ABC, abstractmethod

class MachineClientABS(ABC):

    @abstractmethod
    async def run(self, *args, **kwargs) -> None:
        pass


