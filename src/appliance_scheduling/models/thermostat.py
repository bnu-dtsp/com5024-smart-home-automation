from src.appliance_scheduling.exceptions.thermostat_error import ThermostatError


class Thermostat():
    heating_on: bool
    temperature: int | None
    max_temp: int
    min_temp: int

    def __init__(self, heating_on: bool, temperature: int, max_temp: int, min_temp: int):
            self.heating_on = heating_on
            self.temperature = temperature
            self.max_temp = max_temp
            self.min_temp = min_temp

    def turn_heating_on_off(self, turn_on: bool):
        if turn_on and not self.temperature:
            raise ThermostatError("Temperature not set")
        self.heating_on = turn_on

    def set_temperature(self, new_temp: int):
        if new_temp > self.max_temp:
            raise ThermostatError(f"Temperature out of bounds. {new_temp}°C too high.")
        elif new_temp < self.min_temp:
             raise ThermostatError(f"Temperature out of bounds. {new_temp}°C too low.")
        self.temperature = new_temp