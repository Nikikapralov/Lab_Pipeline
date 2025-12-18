import json
import logging
from typing import TYPE_CHECKING, TypeVar, Generic, Any

import settings

if TYPE_CHECKING:
    pass

from communication_utils.queue_connections.queue_consumers.queue_consumer_abs import QueueConsumerKafkaABS
from consumers.src.process_consumers.process_consumers_abs.process_consumers_abs import ProcessConsumerABS
from consumers.src.machine_workers.machine_workers_abs.machine_workers_abs import MachineWorkerABS

QC = TypeVar("QC", bound=QueueConsumerKafkaABS)
AMW = TypeVar("AMW", bound=MachineWorkerABS)

class SimpleProcessConsumer(ProcessConsumerABS, Generic[QC]):
    MAX_RESTARTS = 10

    def __init__(self, queue_consumer: QC, name: str, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.queue_consumer: QC = queue_consumer
        self.name: str = name
        self.restart_counter = 0

    async def run(self) -> None:

        while True:
            try:
                async for message in self.queue_consumer.consume():
                    value_json: dict[str, Any] = json.loads(message.value)
                    worker: AMW = settings.WORKER_TYPES[value_json["type"]]
                    worker.perform_compute(value_json)
                    self.restart_counter = 0

            except Exception as e:
                if self.restart_counter <= self.MAX_RESTARTS:
                    logging.getLogger(__name__).exception(msg="Exception while consuming message, restarting...",
                                                          exc_info=e)
                    self.restart_counter += 1
                    continue

                logging.getLogger(__name__).exception(msg="Too many exceptions, error critical, shutting down...",
                                                      exc_info=e)
                return

