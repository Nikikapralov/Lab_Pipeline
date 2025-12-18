import logging
from time import sleep
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    pass

from consumers.src.machine_workers.machine_workers_abs.machine_workers_abs import MachineWorkerABS


class PCRThermocyclerWorker(MachineWorkerABS):

    @staticmethod
    def perform_compute(message: str):
        logging.getLogger(__name__).info(f"Performing PCR Thermocycler work...{message}")
        sleep(5)
        return True

