from typing import TYPE_CHECKING

if TYPE_CHECKING:
    pass

from abc import abstractmethod, ABC


class QueueConsumerABS(ABC):
    """
    A QueueConsumer Facade that abstracts away the implementation details of the
    queue consume actions.
    """

    def __init__(self, queue_consumer, name: str):
        self.queue_consumer = queue_consumer
        self.name: str = name

    @abstractmethod
    async def consume(self):
        pass