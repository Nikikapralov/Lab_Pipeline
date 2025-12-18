from typing import TYPE_CHECKING

if TYPE_CHECKING:
    pass

from dataclasses import dataclass
from communication_utils.messages.messages_abs.message_abs import MessageABS


@dataclass
class ResultMessage(MessageABS):
    type: str
    result_file_path: str
    encoding: str | None
