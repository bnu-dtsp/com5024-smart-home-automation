class Thermostat():
    heating_on: bool
    temperature: int

    def __init__(self, heating_on: bool, temperature: int, ):
            self.heating_on = heating_on
            self.temperature = temperature