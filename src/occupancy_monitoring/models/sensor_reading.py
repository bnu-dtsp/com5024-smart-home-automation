import datetime

from src.occupancy_monitoring.models.sensor import Sensor

class SensorReading():
    sensor: Sensor
    occupied: bool
    timestamp: datetime.datetime

    def __init__(self, sensor: Sensor, occupied: bool, timestamp: datetime.datetime = datetime.datetime.now()):
        self.sensor = sensor
        self.occupied = occupied
        self.timestamp = timestamp
