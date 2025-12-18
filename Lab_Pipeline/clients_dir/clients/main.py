from typing import TYPE_CHECKING, TypeVar

from machine_clients.machine_clients_abs.machine_client_abs import MachineClientABS
from machine_clients.machines.pcr_thermocycler import PCRThermocycler
from machine_clients.machines.spectrophotometer import Spectrophotometer
from communication_utils.messages.result_message.message import ResultMessage
from communication_utils.queue_connections.queue_producers.queue_producer_kafka import QueueProducerKafkaLogging

if TYPE_CHECKING:
    pass

import asyncio
import logging
from aiokafka import AIOKafkaProducer
import settings
from communication_utils.loggers.utils import initiate_logging






async def main():
    queue_producer_pcr: QueueProducerKafkaLogging = QueueProducerKafkaLogging(
        queue_producer=AIOKafkaProducer(
            bootstrap_servers="localhost:9092"
        ),
        name="Thermocycler_producer_connection"
    )

    queue_producer_photometer: QueueProducerKafkaLogging = QueueProducerKafkaLogging(
        queue_producer=AIOKafkaProducer(
            bootstrap_servers="localhost:9092",
        ),
        name="Spectrophotometer_producer_connection"
    )

    pcr_thermocycler: MachineClientABS = PCRThermocycler(
        name="Thermocycler_1",
        queue_producer=queue_producer_pcr,
        message_class=ResultMessage
    )

    photometer: MachineClientABS = Spectrophotometer(
        name="Spectrophotometer_1",
        queue_producer=queue_producer_photometer,
        message_class=ResultMessage
    )

    tasks: list[asyncio.Task] = []

    tasks.append(asyncio.create_task(pcr_thermocycler.run(file_paths=settings.THERMOCYCLER_DATA,
                                                          topic="my_topic")))
    tasks.append(asyncio.create_task(photometer.run(file_paths=settings.PHOTOMETER_DATA,
                                                    topic="my_topic")))

    await asyncio.gather(*tasks)


if __name__ == '__main__':
    listener = initiate_logging(log_file_path=settings.LOG_FILE_PATH)

    try:
        asyncio.run(main())

    except Exception as e:
        logging.getLogger(__name__).exception(msg=f"Unexpected error occurred. Program shutting down.\n")

    finally:
        listener.stop()