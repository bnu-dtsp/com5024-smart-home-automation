from datetime import time

from src.appliance_scheduling.exceptions.schedule_error import ScheduleError
from src.appliance_scheduling.exceptions.thermostat_error import ThermostatError


class Schedule():
    name: str
    start_time: time
    end_time: time
    temperature: int

    def __init__(self, name: str, start_time: time, end_time: time, temperature: int):
        if start_time >= end_time:
            raise ScheduleError(f"Schedule start at {start_time}, and end at {end_time} not valid. Schedule must start before it ends.")

        self.name = name
        self.start_time = start_time
        self.end_time = end_time
        self.temperature = temperature