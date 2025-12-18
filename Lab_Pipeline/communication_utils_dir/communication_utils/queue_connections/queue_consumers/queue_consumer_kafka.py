import logging
from typing import TYPE_CHECKING, Any, AsyncGenerator

if TYPE_CHECKING:
    from aiokafka import AIOKafkaConsumer

from communication_utils.queue_connections.queue_consumers.queue_consumer_abs import QueueConsumerABS

class QueueConsumerKafka(QueueConsumerABS):

    def __init__(self, queue_consumer: AIOKafkaConsumer, name: str):
        super().__init__(queue_consumer, name)
        self.is_running: bool = False


    async def consume(self) -> AsyncGenerator[Any, Any]:
        if not self.is_running:
            await self.queue_consumer.start()
            self.is_running = True

        try: # Loop on messages - Exception most likely to be connection break.
            async for message in self.queue_consumer:
                yield message

        except Exception as e:
            logging.getLogger(__name__).exception(e)
            raise # Bubble the exception for main thread to restart consumer.

        finally:
            await self.queue_consumer.stop()
            self.is_running = False

