from typing import TYPE_CHECKING

if TYPE_CHECKING:
    pass

from abc import ABC, abstractmethod


class MachineWorkerABS(ABC):

    class_type = "MachineWorkerABS"

    @staticmethod
    @abstractmethod
    def perform_compute(message):
        pass
