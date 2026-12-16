import pytest

from src.Security_and_Safety.Security import securitySensors


def test_security_sensors_initial_state():
    security = securitySensors()

    assert security.name == "Home Security System"
    assert not security.motionDetected
    assert not security.door1Open
    assert not security.door2Open
    assert not security.window1Open
    assert not security.window2Open
    assert not security.alarmTriggered
    assert not security.alarmDisabled


def test_custom_name_and_clear_sensors():
    security = securitySensors("Test Security")
    security.motionDetected = True
    security.door1Open = True
    security.door2Open = True
    security.window1Open = True
    security.window2Open = True

    security.clearSensors()

    assert security.name == "Test Security"
    assert not security.motionDetected
    assert not security.door1Open
    assert not security.door2Open
    assert not security.window1Open
    assert not security.window2Open


def test_process_sensors_updates_all_sensor_flags(monkeypatch):
    security = securitySensors()
    monkeypatch.setattr("builtins.input", lambda prompt: "no")

    security.processSensors("m12op")

    assert security.motionDetected
    assert security.door1Open
    assert security.door2Open
    assert security.window1Open
    assert security.window2Open
    assert not security.alarmDisabled
    assert security.alarmTriggered


def test_process_sensors_acknowledges_and_disables_alarm(monkeypatch):
    security = securitySensors()

    security.processSensors("d")

    assert security.alarmDisabled
    assert not security.alarmTriggered


def test_process_sensors_acknowledgment_within_timeout(monkeypatch):
    security = securitySensors()
    security.motionDetected = True
    monkeypatch.setattr("builtins.input", lambda prompt: " D ")
    clock = iter([100, 105])
    monkeypatch.setattr("src.Security_and_Safety.Security.Time.time", lambda: next(clock))

    security.processSensors("m")

    assert security.alarmDisabled
    assert not security.alarmTriggered
    assert not security.motionDetected


def test_process_sensors_wrong_acknowledgment_triggers_alarm(monkeypatch):
    security = securitySensors()
    monkeypatch.setattr("builtins.input", lambda prompt: "n")
    clock = iter([100, 105])
    monkeypatch.setattr("src.Security_and_Safety.Security.Time.time", lambda: next(clock))

    security.processSensors("1")

    assert security.door1Open
    assert security.alarmTriggered
    assert not security.alarmDisabled


def test_process_sensors_alarm_triggers_after_timeout(monkeypatch):
    security = securitySensors()
    monkeypatch.setattr("builtins.input", lambda prompt: "d")
    clock = iter([100, 111])
    monkeypatch.setattr("src.Security_and_Safety.Security.Time.time", lambda: next(clock))

    security.processSensors("p")

    assert security.window2Open
    assert security.alarmTriggered
    assert not security.alarmDisabled


def test_process_sensors_empty_choice_exits(monkeypatch):
    security = securitySensors()

    with pytest.raises(SystemExit):
        security.processSensors("")


def test_sound_alarm_prints_and_sends_notification(monkeypatch, capsys):
    security = securitySensors()
    sent = []

    monkeypatch.setattr(
        security.notifier,
        "notify",
        lambda recipient, message: sent.append((recipient, message)),
    )

    security.soundAlarm()

    assert "Alarm sounding! The authorities will be notified." in capsys.readouterr().out
    assert len(sent) == 1
    assert sent[0][0] is security.recipient
    assert sent[0][1] == (
        "Security Alert: Alarm triggered! Authorities have been notified."
    )


def test_example_feature_passes_normalized_choice(monkeypatch):
    security = securitySensors()
    received = []
    monkeypatch.setattr("builtins.input", lambda prompt: " M  ")
    monkeypatch.setattr(security, "processSensors", received.append)

    security.example_feature()

    assert received == ["m"]
