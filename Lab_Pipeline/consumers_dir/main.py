import logging
from typing import Type
from aiokafka import AIOKafkaConsumer
from communication_utils.loggers.utils import initiate_logging
import asyncio

from consumers.src.process_consumers.process_machine_consumer.simple_process_consumer import SimpleProcessConsumer
from communication_utils.queue_connections.queue_consumers.queue_consumer_kafka import QueueConsumerKafka


async def start_process(consumer_class: Type[SimpleProcessConsumer]):
    consumer = consumer_class(
        queue_consumer=QueueConsumerKafka(
            queue_consumer=AIOKafkaConsumer(
            "my_topic",
            bootstrap_servers="localhost:9092",
            group_id="my_group",
        ),
            name=QueueConsumerKafka.__name__,

        ),
        name=consumer_class.__name__,
    )
    await consumer.run()


async def main():
    await start_process(SimpleProcessConsumer)



if __name__ == "__main__":
    initiate_logging(log_file_path="logs.txt")
    try:
        asyncio.run(main())
    except Exception as e:
        logging.getLogger(__name__).exception(e)
