import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    pass


from queue import Queue
import logging
import logging.handlers

def initiate_logging(log_file_path: str) -> logging.handlers.QueueListener:
    """
    Initiate the singleton logger for the module,
    including formatters, queues, handlers and listeners
    needed for concurrent, non blocking logging.

    :return: The listener instance.
    """
    queue: Queue = Queue(-1)

    handler: logging.handlers.QueueHandler = logging.handlers.QueueHandler(queue)
    root: logging.Logger = logging.getLogger()
    root.setLevel(logging.INFO)
    root.addHandler(handler)

    formatter: logging.Formatter  = logging.Formatter('%(asctime)s,%(name)s,%(levelname)s,%(message)s')

    file_handler: logging.FileHandler = logging.FileHandler(log_file_path)
    file_handler.setFormatter(formatter)

    console_handler: logging.StreamHandler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    listener: logging.handlers.QueueListener = logging.handlers.QueueListener(queue,
                                                                              file_handler, console_handler)
    listener.start()
    return listener