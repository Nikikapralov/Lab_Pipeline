from consumers.src.machine_workers.machine_workers.pcr_thermocycler_worker import PCRThermocyclerWorker
from consumers.src.machine_workers.machine_workers.spectrophotometer_worker import SpectrophotometerWorker

WORKER_TYPES = {
    "Spectrophotometer": SpectrophotometerWorker,
    "PCR_Thermocycler": PCRThermocyclerWorker,
}