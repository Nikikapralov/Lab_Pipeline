import logging
from time import sleep
from typing import TYPE_CHECKING, Type, TypeVar, Generic

if TYPE_CHECKING:
    from communication_utils.messages.messages_abs.message_abs import MessageABS
    from communication_utils.queue_connections.queue_producers.queue_producer_abs import QueueProducerKafkaABS


from json import dumps
from dataclasses import asdict
import asyncio

from clients.machine_clients.machine_clients_abs.machine_client_abs import MachineClientABS

M = TypeVar("M", bound="MessageABS")
QP = TypeVar("QP", bound="QueueProducerKafkaABS")


class SimpleMachineClient(MachineClientABS, Generic[M, QP]):
    """
    A simple machine client, in our case: Centrifuge, PCR Thermocycler or a Spectrophotometer.
    """

    class_type: str = "SimpleMachineClient"

    def __init__(self, name: str, message_class: Type[M],
                 queue_producer: QP, *args, **kwargs):

        super().__init__(*args, **kwargs)
        self.name: str = name
        self.queue_producer: QP = queue_producer
        self.message_class: Type[M] = message_class

    async def _send_message(self, message: M,
                     queue_producer: QP, topic: str) -> None:

        message_json: str = dumps(asdict(message), default=str)
        await queue_producer.upload(message=message_json, topic=topic, encoding=message.encoding)
        logging.getLogger(__name__).info(f"{self.name} sent message to queue - {queue_producer.name}: {str(message)}")

    def _generate_message(self, file_path: str) -> M:
        new_message: M = self.message_class(
            result_file_path=file_path,
            encoding="utf-8",
            type=self.class_type
        )
        logging.getLogger(__name__).info(f"{self.name} generated message - {str(new_message)}")
        return new_message

    async def run(self, file_paths: list[str], topic: str) -> None:
        tasks: list[asyncio.Task] = []

        for file_path in file_paths:
            message: M = self._generate_message(file_path)
            tasks.append(
                asyncio.create_task(self._send_message(message=message,
                                     queue_producer=self.queue_producer,
                                                       topic=topic)
                                    )
            )
        await asyncio.gather(*tasks)




