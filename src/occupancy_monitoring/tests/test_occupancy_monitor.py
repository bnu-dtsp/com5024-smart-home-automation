import datetime

import pytest

from src.occupancy_monitoring.exceptions.sensor_error import SensorError
from src.occupancy_monitoring.models.occupancy_state import OccupancyState
from src.occupancy_monitoring.models.sensor import Sensor
from src.occupancy_monitoring.models.sensor_reading import SensorReading
from src.occupancy_monitoring.occupancy_monitor import OccupancyMonitor

SENSORS = [Sensor("Sensor 1"), Sensor("Sensor 2"), Sensor("Sensor 3")]

def test_occupancy_state_occupied():
    monitor = OccupancyMonitor(SENSORS)
    monitor.record_reading(
        SensorReading(SENSORS[0], True, datetime.datetime.now() - datetime.timedelta(hours=1))
    )
    monitor.record_reading(
        SensorReading(SENSORS[1], False, datetime.datetime.now() - datetime.timedelta(hours=1, minutes=30))
    )
    monitor.record_reading(
        SensorReading(SENSORS[2], True, datetime.datetime.now() - datetime.timedelta(hours=0, minutes=30))
    )

    assert monitor.get_occupancy() == OccupancyState.OCCUPIED and not monitor.is_unoccupied()


def test_occupancy_state_unoccupied():
    monitor = OccupancyMonitor(SENSORS)
    monitor.record_reading(
        SensorReading(SENSORS[0], False, datetime.datetime.now() - datetime.timedelta(hours=1))
    )
    monitor.record_reading(
        SensorReading(SENSORS[1], False, datetime.datetime.now() - datetime.timedelta(hours=1, minutes=30))
    )
    monitor.record_reading(
        SensorReading(SENSORS[2], False, datetime.datetime.now() - datetime.timedelta(hours=0, minutes=30))
    )

    assert monitor.get_occupancy() == OccupancyState.UNOCCUPIED and monitor.is_unoccupied()


def test_occupancy_state_unknown():
    monitor = OccupancyMonitor(SENSORS)
    monitor.record_reading(
        SensorReading(SENSORS[0], False, datetime.datetime.now() - datetime.timedelta(hours=2, minutes=30))
    )
    monitor.record_reading(
        SensorReading(SENSORS[1], False, datetime.datetime.now() - datetime.timedelta(hours=1, minutes=30))
    )
    monitor.record_reading(
        SensorReading(SENSORS[2], False, datetime.datetime.now() - datetime.timedelta(hours=0, minutes=30))
    )

    assert monitor.get_occupancy() == OccupancyState.UNKNOWN and not monitor.is_unoccupied()


def test_occupancy_state_unknown_when_sensor_has_no_readings():
    monitor = OccupancyMonitor(SENSORS)
    monitor.record_reading(
        SensorReading(SENSORS[0], False, datetime.datetime.now() - datetime.timedelta(hours=1))
    )
    monitor.record_reading(
        SensorReading(SENSORS[1], False, datetime.datetime.now() - datetime.timedelta(hours=1, minutes=30))
    )

    assert monitor.get_occupancy() == OccupancyState.UNKNOWN and not monitor.is_unoccupied()


def test_occupancy_state_unknown_when_no_readings_recorded():
    monitor = OccupancyMonitor(SENSORS)

    assert monitor.get_occupancy() == OccupancyState.UNKNOWN and not monitor.is_unoccupied()


def test_sensor_details_unknown_when_sensor_has_no_readings():
    monitor = OccupancyMonitor(SENSORS)
    monitor.record_reading(
        SensorReading(SENSORS[0], True, datetime.datetime.now() - datetime.timedelta(hours=1))
    )

    details = {detail["sensor"]: detail["state"] for detail in monitor.get_sensor_details()}

    assert details["Sensor 1"] == OccupancyState.OCCUPIED
    assert details["Sensor 2"] == OccupancyState.UNKNOWN
    assert details["Sensor 3"] == OccupancyState.UNKNOWN


def test_occupancy_state_unknown_when_occupied_sensor_is_stale():
    monitor = OccupancyMonitor(SENSORS)
    monitor.record_reading(
        SensorReading(SENSORS[0], True, datetime.datetime.now() - datetime.timedelta(hours=3))
    )
    monitor.record_reading(
        SensorReading(SENSORS[1], False, datetime.datetime.now() - datetime.timedelta(hours=1))
    )
    monitor.record_reading(
        SensorReading(SENSORS[2], False, datetime.datetime.now() - datetime.timedelta(minutes=30))
    )

    assert monitor.get_occupancy() == OccupancyState.UNKNOWN and not monitor.is_unoccupied()


def test_occupancy_state_occupied_takes_priority_over_unknown():
    monitor = OccupancyMonitor(SENSORS)
    monitor.record_reading(
        SensorReading(SENSORS[0], False, datetime.datetime.now() - datetime.timedelta(hours=3))
    )
    monitor.record_reading(
        SensorReading(SENSORS[1], True, datetime.datetime.now() - datetime.timedelta(hours=1))
    )
    monitor.record_reading(
        SensorReading(SENSORS[2], False, datetime.datetime.now() - datetime.timedelta(minutes=30))
    )

    assert monitor.get_occupancy() == OccupancyState.OCCUPIED and not monitor.is_unoccupied()


def test_latest_reading_used_when_recorded_in_order():
    monitor = OccupancyMonitor(SENSORS)
    monitor.record_reading(
        SensorReading(SENSORS[0], True, datetime.datetime.now() - datetime.timedelta(hours=1))
    )
    monitor.record_reading(
        SensorReading(SENSORS[0], False, datetime.datetime.now() - datetime.timedelta(minutes=10))
    )
    monitor.record_reading(
        SensorReading(SENSORS[1], False, datetime.datetime.now() - datetime.timedelta(minutes=30))
    )
    monitor.record_reading(
        SensorReading(SENSORS[2], False, datetime.datetime.now() - datetime.timedelta(minutes=30))
    )

    assert monitor.get_occupancy() == OccupancyState.UNOCCUPIED and monitor.is_unoccupied()


def test_latest_reading_used_when_recorded_out_of_order():
    monitor = OccupancyMonitor(SENSORS)
    monitor.record_reading(
        SensorReading(SENSORS[0], False, datetime.datetime.now() - datetime.timedelta(minutes=10))
    )
    monitor.record_reading(
        SensorReading(SENSORS[0], True, datetime.datetime.now() - datetime.timedelta(hours=1))
    )
    monitor.record_reading(
        SensorReading(SENSORS[1], False, datetime.datetime.now() - datetime.timedelta(minutes=30))
    )
    monitor.record_reading(
        SensorReading(SENSORS[2], False, datetime.datetime.now() - datetime.timedelta(minutes=30))
    )

    assert monitor.get_occupancy() == OccupancyState.UNOCCUPIED and monitor.is_unoccupied()


def test_latest_occupied_reading_used_when_recorded_out_of_order():
    monitor = OccupancyMonitor(SENSORS)
    monitor.record_reading(
        SensorReading(SENSORS[0], True, datetime.datetime.now() - datetime.timedelta(minutes=10))
    )
    monitor.record_reading(
        SensorReading(SENSORS[0], False, datetime.datetime.now() - datetime.timedelta(hours=1))
    )
    monitor.record_reading(
        SensorReading(SENSORS[1], False, datetime.datetime.now() - datetime.timedelta(minutes=30))
    )
    monitor.record_reading(
        SensorReading(SENSORS[2], False, datetime.datetime.now() - datetime.timedelta(minutes=30))
    )

    assert monitor.get_occupancy() == OccupancyState.OCCUPIED and not monitor.is_unoccupied()


def test_stale_reading_ignored_when_newer_reading_exists():
    monitor = OccupancyMonitor(SENSORS)
    monitor.record_reading(
        SensorReading(SENSORS[0], False, datetime.datetime.now() - datetime.timedelta(minutes=10))
    )
    monitor.record_reading(
        SensorReading(SENSORS[0], True, datetime.datetime.now() - datetime.timedelta(hours=5))
    )
    monitor.record_reading(
        SensorReading(SENSORS[1], False, datetime.datetime.now() - datetime.timedelta(minutes=30))
    )
    monitor.record_reading(
        SensorReading(SENSORS[2], False, datetime.datetime.now() - datetime.timedelta(minutes=30))
    )

    assert monitor.get_occupancy() == OccupancyState.UNOCCUPIED


def test_sensor_details_last_reading_is_latest_timestamp():
    latest = datetime.datetime.now() - datetime.timedelta(minutes=10)
    monitor = OccupancyMonitor(SENSORS)
    monitor.record_reading(SensorReading(SENSORS[0], False, latest))
    monitor.record_reading(
        SensorReading(SENSORS[0], True, datetime.datetime.now() - datetime.timedelta(hours=1))
    )
    monitor.record_reading(
        SensorReading(SENSORS[1], False, datetime.datetime.now() - datetime.timedelta(minutes=30))
    )
    monitor.record_reading(
        SensorReading(SENSORS[2], False, datetime.datetime.now() - datetime.timedelta(minutes=30))
    )

    details = {detail["sensor"]: detail for detail in monitor.get_sensor_details()}

    assert details["Sensor 1"]["last_reading"] == latest
    assert details["Sensor 1"]["state"] == OccupancyState.UNOCCUPIED


def test_sensor_details_contains_every_sensor():
    monitor = OccupancyMonitor(SENSORS)
    monitor.record_reading(
        SensorReading(SENSORS[0], True, datetime.datetime.now() - datetime.timedelta(hours=1))
    )
    monitor.record_reading(
        SensorReading(SENSORS[1], False, datetime.datetime.now() - datetime.timedelta(hours=1))
    )
    monitor.record_reading(
        SensorReading(SENSORS[2], False, datetime.datetime.now() - datetime.timedelta(hours=1))
    )

    labels = [detail["sensor"] for detail in monitor.get_sensor_details()]

    assert labels == ["Sensor 1", "Sensor 2", "Sensor 3"]


def test_reading_just_inside_stale_threshold_is_not_unknown():
    monitor = OccupancyMonitor(SENSORS)
    for sensor in SENSORS:
        monitor.record_reading(
            SensorReading(sensor, False, datetime.datetime.now() - datetime.timedelta(hours=1, minutes=59))
        )

    assert monitor.get_occupancy() == OccupancyState.UNOCCUPIED


def test_reading_just_outside_stale_threshold_is_unknown():
    monitor = OccupancyMonitor(SENSORS)
    for sensor in SENSORS:
        monitor.record_reading(
            SensorReading(sensor, False, datetime.datetime.now() - datetime.timedelta(hours=2, minutes=1))
        )

    assert monitor.get_occupancy() == OccupancyState.UNKNOWN


def test_custom_sensor_stale_hours():
    monitor = OccupancyMonitor(SENSORS, sensor_stale_hours=1)
    for sensor in SENSORS:
        monitor.record_reading(
            SensorReading(sensor, False, datetime.datetime.now() - datetime.timedelta(hours=1, minutes=30))
        )

    assert monitor.get_occupancy() == OccupancyState.UNKNOWN


def test_record_reading_from_unregistered_sensor_raises_error():
    monitor = OccupancyMonitor(SENSORS)

    with pytest.raises(SensorError):
        monitor.record_reading(
            SensorReading(Sensor("Unregistered Sensor"), True, datetime.datetime.now())
        )


def test_record_reading_timestamp_validation():
    monitor = OccupancyMonitor(SENSORS)

    with pytest.raises(SensorError):
        monitor.record_reading(
            SensorReading(SENSORS[0], True, datetime.datetime.now() + datetime.timedelta(hours=1, minutes=30))
        )
