from enum import StrEnum


class OccupancyState(StrEnum):
    OCCUPIED = "occupied"
    UNOCCUPIED = "unoccupied"
    UNKNOWN = "unknown"