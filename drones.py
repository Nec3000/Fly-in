from pydantic import BaseModel
from enum import Enum


class Hub_type(Enum):
    pass

class DroneHolder:
    '''Has the ability to hold drones'''
    def __init__(self):
        self.name: str
        self.n_drones: int = 0
        self.max_drones = 1

    def enter(self) -> None:
        self.n_drones += 1

    def exit(self) -> None:
        self.n_drones -=1

    def is_full(self) -> bool:
        return self.n_drones == self.max_drones 


class Hub(DroneHolder):
    def __init__(self):
        super().__init__()
        self.coords: tuple[int, int]
        self.connections: list[Connection]
        self.type: Hub_type

    def get_cost(self) -> int:
        '''Number of turns that takes to access this hub'''
        return 2 if self.type == RESTRICTED else 1 

    def is_final(self) -> bool:
        return self.type == FINAL

    def has_priority(self) -> bool:
        return self.type == PRIORITY


class Connection(DroneHolder):
    def __init__(self):
        super().__init__()
        self.origin: Hub
        self.destination: Hub


class Drone:
    def __init__(self):
        self.actual: DroneHolder
        self.id: int

    def format_id(self) -> str:
        return f"D{self.id}"



class Config(BaseModel):
    def __int__(self):
        self._ndrones:int =Field(ge=0)
        self._