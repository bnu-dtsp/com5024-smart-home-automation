import datetime
from typing import TypedDict, Optional

from src.occupancy_monitoring.models.occupancy_state import OccupancyState


class SensorDetails(TypedDict):
    sensor: str
    state: OccupancyState
    last_reading: Optional[datetime.datetime]