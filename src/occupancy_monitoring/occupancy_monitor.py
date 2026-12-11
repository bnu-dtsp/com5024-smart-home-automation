import datetime
from typing import TypedDict, Optional

from src.occupancy_monitoring.exceptions.sensor_error import SensorError
from src.occupancy_monitoring.models.occupancy_state import OccupancyState
from src.occupancy_monitoring.models.sensor import Sensor
from src.occupancy_monitoring.models.sensor_reading import SensorReading


class SensorDetails(TypedDict):
    sensor: str
    state: OccupancyState
    last_reading: Optional[datetime.datetime]


class OccupancyMonitor:
    sensor_readings: dict[Sensor, list[SensorReading]]
    sensor_stale_hours: int

    def __init__(self, sensors: list[Sensor], sensor_stale_hours: int = 2):
        self.sensor_readings = {}
        for sensor in sensors:
            self.sensor_readings[sensor] = []
        self.sensor_stale_hours = sensor_stale_hours

    def record_reading(self, reading: SensorReading):
        if reading.sensor not in self.sensor_readings:
            raise SensorError(f"Reading from {reading.sensor.label} not part of sensor list")
        self.sensor_readings[reading.sensor].append(reading)

    def get_sensor_details(self) -> list[SensorDetails]:
        sensor_details: list[SensorDetails] = []
        for sensor in self.sensor_readings:
            readings = self.sensor_readings[sensor]
            readings.sort(key=lambda reading: reading.timestamp, reverse=True)

            state: OccupancyState = OccupancyState.UNKNOWN
            last_reading: Optional[datetime.datetime] = None
            if len(readings) > 0:
                last_reading = readings[0].timestamp
                time_delta = datetime.datetime.now() - last_reading
                if time_delta.total_seconds() / 3600 > self.sensor_stale_hours:
                    state = OccupancyState.UNKNOWN
                elif readings[0].occupied:
                    state = OccupancyState.OCCUPIED
                else:
                    state = OccupancyState.UNOCCUPIED

            sensor_details.append({
                "sensor": sensor.label,
                "state": state,
                "last_reading": last_reading,
            })
        return sensor_details

    def get_occupancy(self) -> OccupancyState:
        occupied: bool = False
        unknown: bool = False
        for sensor in self.get_sensor_details():
            if sensor["state"] == OccupancyState.OCCUPIED:
                occupied = True
            if sensor["state"] == OccupancyState.UNKNOWN:
                unknown = True

        if occupied:
            return OccupancyState.OCCUPIED
        if unknown:
            return OccupancyState.UNKNOWN
        return OccupancyState.UNOCCUPIED

    def is_unoccupied(self) -> bool:
        # Intentionally returns occupied if sensor state is unknown to prevent fire suppression systems activating
        # with people inside.
        return self.get_occupancy() == OccupancyState.UNOCCUPIED
