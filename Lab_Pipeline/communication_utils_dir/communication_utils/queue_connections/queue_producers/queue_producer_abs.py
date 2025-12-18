from typing import TYPE_CHECKING, TypeVar


if TYPE_CHECKING:
    pass


from abc import ABC, abstractmethod


class QueueProducerKafkaABS(ABC):

    @abstractmethod
    def __init__(self, queue_producer, name: str):
        self.queue_producer = queue_producer
        self.name: str = name

    @abstractmethod
    async def upload(self, message: str, topic: str, encoding: str = None) -> None:
        pass