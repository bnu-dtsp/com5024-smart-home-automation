import pytest

from src.fire_safety.fire_safety import FireDetector, FireSafetySystem


class TestFireDetector:
    @pytest.mark.parametrize(
        ("smoke_detected", "heat_detected", "expected"),
        [
            (True, True, True),
            (True, False, False),
            (False, True, False),
            (False, False, False),
        ],
    )
    def test_confirm_fire(self, smoke_detected, heat_detected, expected):
        assert FireDetector.confirm_fire(smoke_detected, heat_detected) is expected

    @pytest.mark.parametrize(
        ("smoke_detected", "heat_detected"),
        [("False", True), (True, None), (1, True)],
    )
    def test_rejects_invalid_readings(self, smoke_detected, heat_detected):
        with pytest.raises(ValueError):
            FireDetector.confirm_fire(smoke_detected, heat_detected)


class TestFireSafetySystem:
    @pytest.mark.parametrize(
        ("smoke_detected", "heat_detected"),
        [(True, False), (False, True), (False, False)],
    )
    def test_leaves_alert_and_sprinklers_off_without_confirmed_fire(
        self, smoke_detected, heat_detected
    ):
        response = FireSafetySystem.evaluate(smoke_detected, heat_detected, False)

        assert response.evacuation_alert is False
        assert response.sprinklers_active is False
        assert response.warning is None

    @pytest.mark.parametrize(
        ("occupied", "sprinklers_active"), [(False, True), (True, False), (None, False)]
    )
    def test_alerts_on_confirmed_fire_and_only_sprinkles_if_empty(
        self, occupied, sprinklers_active
    ):
        response = FireSafetySystem.evaluate(True, True, occupied)

        assert response.evacuation_alert is True
        assert response.sprinklers_active is sprinklers_active
        assert response.warning is None

    @pytest.mark.parametrize("occupied", [0, "empty"])
    def test_keeps_alert_on_when_occupancy_reading_is_invalid(self, occupied):
        response = FireSafetySystem.evaluate(True, True, occupied)

        assert response.evacuation_alert is True
        assert response.sprinklers_active is False
        assert "Occupancy reading" in response.warning

    @pytest.mark.parametrize(
        ("smoke_detected", "heat_detected"), [(None, True), (True, "hot")]
    )
    def test_reports_invalid_smoke_or_heat_readings(self, smoke_detected, heat_detected):
        response = FireSafetySystem.evaluate(smoke_detected, heat_detected, False)

        assert response.evacuation_alert is False
        assert response.sprinklers_active is False
        assert "Smoke and heat readings" in response.warning
