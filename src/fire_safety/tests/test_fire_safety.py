import pytest

from src.fire_safety.fire_safety import FireDetector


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
    pass
