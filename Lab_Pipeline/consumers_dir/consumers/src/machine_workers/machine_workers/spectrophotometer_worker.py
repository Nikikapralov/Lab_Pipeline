import logging
from abc import abstractmethod
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    pass

from time import sleep
from consumers.src.machine_workers.machine_workers_abs.machine_workers_abs import MachineWorkerABS


class SpectrophotometerWorker(MachineWorkerABS):

    @staticmethod
    def perform_compute(message: str):
        logging.getLogger(__name__).info(f"Performing Spectrophotometer work...{message}")
        sleep(5)
        return True
