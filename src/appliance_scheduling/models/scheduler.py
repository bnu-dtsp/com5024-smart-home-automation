import pandas
from datetime import time

from src.appliance_scheduling.exceptions.scheduler_error import SchedulerError
from src.appliance_scheduling.exceptions.thermostat_error import ThermostatError
from src.appliance_scheduling.models.schedule import Schedule
from src.appliance_scheduling.models.thermostat import Thermostat


class Scheduler():
    thermostat: Thermostat
    schedules: list[Schedule]

    def __init__(self, schedules: list[Schedule], thermostat: Thermostat):
        self.thermostat = thermostat
        self.schedules = schedules
    
    def get_active_schedule(self, time_now: time) -> Schedule:
        for schedule in self.schedules:
            if schedule.end_time > time_now > schedule.start_time:
                return schedule
        return None

    def apply_schedule(self, time_now: time):
        schedule_to_apply = self.get_active_schedule(time_now)
        if schedule_to_apply:
            Thermostat.set_temperature(self.thermostat, schedule_to_apply.temperature)
            Thermostat.turn_heating_on_off(self.thermostat, True)
        else:
            Thermostat.turn_heating_on_off(self.thermostat, False)

    def add_schedule(self, schedule: Schedule):
        temperature = schedule.temperature
        if any(s.name == schedule.name for s in self.schedules):
            raise SchedulerError(f"{schedule.name} already exists.")
        elif temperature > self.thermostat.max_temp:
            raise ThermostatError(f"Temperature out of bounds. {temperature}°C too high.")
        elif temperature < self.thermostat.min_temp:
            raise ThermostatError(f"Temperature out of bounds. {temperature}°C too low.")
        for s in self.schedules:
            if schedule.start_time < s.end_time and s.start_time < schedule.end_time:
                raise SchedulerError(f"New schedule cannot overlap with existing schedule {s.name}.")
        self.schedules.append(schedule)

    def delete_schedule(self, schedule_name: str, time_now: time):
        schedule_to_delete = next((s for s in self.schedules if s.name == schedule_name), None)
        if schedule_to_delete is None:
            raise SchedulerError(f"{schedule_name} does not exist.")
        active_schedule = self.get_active_schedule(time_now)
        if active_schedule is not None and active_schedule.name == schedule_name:
            raise SchedulerError(f"Cannot delete {schedule_name}, it is currently active")
        self.schedules.remove(schedule_to_delete)
    
    def get_all_schedules_table(self) -> pandas.DataFrame:
        schedule_list = []
        for s in self.schedules:
            schedule_list.append([s.name, s.start_time, s.end_time, s.temperature])
        
        return pandas.DataFrame(schedule_list, columns =["Name", "Start", "End", "Temperature"])

    def get_active_schedule_table(self, time_now: time) -> pandas.DataFrame | str :
        active_schedule = self.get_active_schedule(time_now)
        if active_schedule:
            schedule_list = [[active_schedule.name, active_schedule.start_time, active_schedule.end_time, active_schedule.temperature]]
            return pandas.DataFrame(schedule_list, columns=["Name", "Start", "End", "Temperature"])
        else:
            return "None active"