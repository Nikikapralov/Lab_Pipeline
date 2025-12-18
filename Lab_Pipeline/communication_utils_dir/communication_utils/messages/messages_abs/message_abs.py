from typing import TYPE_CHECKING

if TYPE_CHECKING:
    pass

from dataclasses import dataclass
from abc import ABC

@dataclass
class MessageABS(ABC):
    type: str
    result_file_path: str
    encoding: str | None


