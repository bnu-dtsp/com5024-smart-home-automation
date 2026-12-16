import datetime
from typing import Optional

from src.occupancy_monitoring.exceptions.sensor_error import SensorError
from src.occupancy_monitoring.models.occupancy_state import OccupancyState
from src.occupancy_monitoring.models.sensor import Sensor
from src.occupancy_monitoring.models.sensor_reading import SensorReading
from src.occupancy_monitoring.models.sensor_details import SensorDetails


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
        elif reading.timestamp > datetime.datetime.now():
            raise SensorError(f"Reading from {reading.sensor.label} at {reading.timestamp} not valid time")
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

    @staticmethod
    def demo_occupancy():
        print("Instantiating Sensors...")
        sensor_1, sensor_2, sensor_3 = Sensor("Sensor 1"), Sensor("Sensor 2"), Sensor("Sensor 3")
        monitor = OccupancyMonitor([sensor_1, sensor_2, sensor_3])
        print("Which situation would you like to demo?")
        print("1. Occupied")
        print("2. Unoccupied")
        print("3. Unknown (Sensor Failure)")
        user_choice: str = "0"
        while user_choice not in ["1", "2", "3"]:
            user_choice = input("(1, 2, 3) > ")
        print("Instantiating Sensor Readings...")
        if user_choice == "1":
            monitor.record_reading(
                SensorReading(sensor_1, True, datetime.datetime.now() - datetime.timedelta(hours=1))
            )
            monitor.record_reading(
                SensorReading(sensor_2, False, datetime.datetime.now() - datetime.timedelta(hours=1, minutes=30))
            )
            monitor.record_reading(
                SensorReading(sensor_3, True, datetime.datetime.now() - datetime.timedelta(hours=0, minutes=30))
            )
        elif user_choice == "2":
            monitor.record_reading(
                SensorReading(sensor_1, False, datetime.datetime.now() - datetime.timedelta(hours=1))
            )
            monitor.record_reading(
                SensorReading(sensor_2, False, datetime.datetime.now() - datetime.timedelta(hours=1, minutes=30))
            )
            monitor.record_reading(
                SensorReading(sensor_3, False, datetime.datetime.now() - datetime.timedelta(hours=0, minutes=30))
            )
        else:
            monitor.record_reading(
                SensorReading(sensor_1, False, datetime.datetime.now() - datetime.timedelta(hours=2, minutes=30))
            )
            monitor.record_reading(
                SensorReading(sensor_2, False, datetime.datetime.now() - datetime.timedelta(hours=1, minutes=30))
            )
            monitor.record_reading(
                SensorReading(sensor_3, False, datetime.datetime.now() - datetime.timedelta(hours=0, minutes=30))
            )
        readings = monitor.get_sensor_details()
        print("Readings:\n")
        for sensor in readings:
            formatted_time: str = "N/A"
            if sensor["last_reading"]:
                formatted_time = sensor['last_reading'].strftime('%Y-%m-%d %H:%M:%S')
            print(f"Sensor       : {sensor['sensor']}")
            print(f"State        : {sensor['state']}")
            print(f"Last Reading : {formatted_time}")
            print()
        print(f"Home Occupancy Status : {monitor.get_occupancy()}")
        print(f"Home Unoccupied       : {monitor.is_unoccupied()}")
