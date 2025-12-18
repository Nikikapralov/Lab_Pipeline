import logging
from typing import TYPE_CHECKING, TypeVar


from communication_utils.messages.messages_abs.message_abs import MessageABS

if TYPE_CHECKING:
    from aiokafka import AIOKafkaProducer

M = TypeVar("M", bound=MessageABS)

from communication_utils.queue_connections.queue_producers.queue_producer_abs import QueueProducerKafkaABS


class QueueProducerKafkaLogging(QueueProducerKafkaABS):

    def __init__(self, queue_producer: AIOKafkaProducer, name: str):
        super().__init__(queue_producer=queue_producer, name=name)
        self.queue_producer = queue_producer
        self.name: str = name
        self.is_running: bool = False

    async def upload(self, message: str, topic: str, encoding: str = None) -> None:

        if not self.is_running:
            await self.queue_producer.start()
            self.is_running = True

        try: #If message not receive, most likely connection break, bubble the error to reestablish connection and try
            # reupload.
            await self.queue_producer.send_and_wait(topic, message.encode(encoding) if encoding else message)
            logging.getLogger(__name__).info(msg=f"{self.name} sent message to topic {topic} - SUCCESS.")

        except Exception as e:
            logging.getLogger(__name__).error(e)
            raise # Bubble the error for main thread.

        finally:
            await self.queue_producer.stop()
            self.is_running = False
