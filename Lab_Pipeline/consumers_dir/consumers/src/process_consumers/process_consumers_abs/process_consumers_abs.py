from typing import TYPE_CHECKING

if TYPE_CHECKING:
    pass

from abc import ABC, abstractmethod


class ProcessConsumerABS(ABC):

    @abstractmethod
    def run(self) -> None:
        pass