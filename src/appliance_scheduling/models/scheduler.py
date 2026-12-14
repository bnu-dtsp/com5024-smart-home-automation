from src.appliance_scheduling.models.schedule import Schedule
from src.appliance_scheduling.models.thermostat import Thermostat


class Scheduler():
    thermostat: Thermostat
    schedules: list[Schedule]

    def __init__(self, schedules: list[Schedule]):
        self.schedules = schedules