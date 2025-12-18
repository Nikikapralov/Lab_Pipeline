from typing import TYPE_CHECKING

if TYPE_CHECKING:
    pass


from clients.machine_clients.simple_machine.simple_machine_client import SimpleMachineClient


class Spectrophotometer(SimpleMachineClient):

    class_type: str = "Spectrophotometer"