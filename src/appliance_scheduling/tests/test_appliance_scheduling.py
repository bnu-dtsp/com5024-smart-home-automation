from datetime import time

import pytest

from src.appliance_scheduling.exceptions.schedule_error import ScheduleError
from src.appliance_scheduling.exceptions.scheduler_error import SchedulerError
from src.appliance_scheduling.exceptions.thermostat_error import ThermostatError
from src.appliance_scheduling.models.schedule import Schedule
from src.appliance_scheduling.models.scheduler import Scheduler
from src.appliance_scheduling.models.thermostat import Thermostat


@pytest.fixture
def thermostat():
    return Thermostat(heating_on=False, temperature=None, max_temp=30, min_temp=0)


@pytest.fixture
def morning_schedule():
    return Schedule("Morning", time(6, 0), time(8, 30), 21)


@pytest.fixture
def evening_schedule():
    return Schedule("Evening", time(17, 30), time(23, 30), 23)


@pytest.fixture
def scheduler(thermostat, morning_schedule, evening_schedule):
    return Scheduler([morning_schedule, evening_schedule], thermostat)


# --- Thermostat ---

def test_thermostat_cannot_turn_on_without_temperature(thermostat):
    with pytest.raises(ThermostatError):
        thermostat.turn_heating_on_off(True)


def test_thermostat_can_turn_off_without_temperature(thermostat):
    thermostat.turn_heating_on_off(False)
    assert thermostat.heating_on is False


def test_thermostat_can_turn_on_once_temperature_is_set(thermostat):
    thermostat.set_temperature(20)
    thermostat.turn_heating_on_off(True)
    assert thermostat.heating_on is True


def test_thermostat_temperature_above_max_raises(thermostat):
    with pytest.raises(ThermostatError):
        thermostat.set_temperature(31)


def test_thermostat_temperature_below_min_raises(thermostat):
    with pytest.raises(ThermostatError):
        thermostat.set_temperature(-1)


def test_thermostat_temperature_at_max_boundary_is_allowed(thermostat):
    thermostat.set_temperature(30)
    assert thermostat.temperature == 30


def test_thermostat_temperature_at_min_boundary_is_allowed(thermostat):
    thermostat.set_temperature(0)
    assert thermostat.temperature == 0


# --- Schedule ---

def test_schedule_start_before_end_is_valid():
    schedule = Schedule("Test", time(6, 0), time(8, 0), 20)
    assert schedule.start_time == time(6, 0)


def test_schedule_start_after_end_raises():
    with pytest.raises(ScheduleError):
        Schedule("Test", time(9, 0), time(8, 0), 20)


def test_schedule_start_equal_end_raises():
    with pytest.raises(ScheduleError):
        Schedule("Test", time(8, 0), time(8, 0), 20)


# --- Scheduler: add_schedule ---

def test_scheduler_add_schedule_succeeds(scheduler):
    new_schedule = Schedule("Night", time(23, 30), time(23, 59), 18)
    scheduler.add_schedule(new_schedule)
    assert new_schedule in scheduler.schedules


def test_scheduler_cannot_add_schedule_with_duplicate_name(scheduler):
    duplicate = Schedule("Morning", time(9, 0), time(10, 0), 19)
    with pytest.raises(SchedulerError):
        scheduler.add_schedule(duplicate)


def test_scheduler_cannot_add_schedule_above_thermostat_max(scheduler):
    too_hot = Schedule("TooHot", time(1, 0), time(2, 0), 31)
    with pytest.raises(ThermostatError):
        scheduler.add_schedule(too_hot)


def test_scheduler_cannot_add_schedule_below_thermostat_min(scheduler):
    too_cold = Schedule("TooCold", time(1, 0), time(2, 0), -1)
    with pytest.raises(ThermostatError):
        scheduler.add_schedule(too_cold)


def test_scheduler_cannot_add_schedule_overlapping_existing_start(scheduler):
    overlapping = Schedule("Clash", time(7, 0), time(9, 0), 19)
    with pytest.raises(SchedulerError):
        scheduler.add_schedule(overlapping)


def test_scheduler_cannot_add_schedule_overlapping_existing_end(scheduler):
    overlapping = Schedule("Clash", time(5, 0), time(7, 0), 19)
    with pytest.raises(SchedulerError):
        scheduler.add_schedule(overlapping)


def test_scheduler_cannot_add_schedule_fully_containing_existing(scheduler):
    engulfing = Schedule("Engulf", time(5, 0), time(9, 0), 19)
    with pytest.raises(SchedulerError):
        scheduler.add_schedule(engulfing)


# --- Scheduler: delete_schedule ---

def test_scheduler_delete_schedule_succeeds(scheduler):
    scheduler.delete_schedule("Evening", time(0, 0))
    assert not any(s.name == "Evening" for s in scheduler.schedules)


def test_scheduler_cannot_delete_schedule_that_does_not_exist(scheduler):
    with pytest.raises(SchedulerError, match="does not exist"):
        scheduler.delete_schedule("Nonexistent", time(0, 0))


def test_scheduler_cannot_delete_currently_active_schedule(scheduler):
    with pytest.raises(SchedulerError, match="currently active"):
        scheduler.delete_schedule("Morning", time(7, 0))


# --- Scheduler: get_active_schedule ---

def test_scheduler_returns_active_schedule_when_active(scheduler, morning_schedule):
    assert scheduler.get_active_schedule(time(7, 0)) == morning_schedule


def test_scheduler_returns_none_when_no_schedule_active(scheduler):
    assert scheduler.get_active_schedule(time(12, 0)) is None


# --- Scheduler: apply_schedule ---

def test_scheduler_apply_schedule_sets_temperature_and_turns_on(scheduler, thermostat):
    scheduler.apply_schedule(time(7, 0))
    assert thermostat.heating_on is True
    assert thermostat.temperature == 21


def test_scheduler_apply_schedule_turns_off_when_none_active(scheduler, thermostat):
    scheduler.apply_schedule(time(12, 0))
    assert thermostat.heating_on is False


# --- Scheduler: table views ---

def test_scheduler_get_all_schedules_table_returns_pandas_dataframe(scheduler):
    import pandas

    table = scheduler.get_all_schedules_table()
    assert isinstance(table, pandas.DataFrame)
    assert len(table) == 2
    assert list(table.columns) == ["Name", "Start", "End", "Temperature"]


def test_scheduler_get_active_schedule_table_returns_active_schedule(scheduler):
    import pandas

    table = scheduler.get_active_schedule_table(time(7, 0))
    assert isinstance(table, pandas.DataFrame)
    assert table.iloc[0]["Name"] == "Morning"


def test_scheduler_get_active_schedule_table_returns_none_active_when_inactive(scheduler):
    assert scheduler.get_active_schedule_table(time(12, 0)) == "None active"
