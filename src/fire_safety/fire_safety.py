from dataclasses import dataclass


class FireDetector:
    @staticmethod
    def confirm_fire(smoke_detected: bool, heat_detected: bool) -> bool:
        if not isinstance(smoke_detected, bool) or not isinstance(heat_detected, bool):
            raise ValueError("Smoke and heat readings must be True or False.")

        return smoke_detected and heat_detected


@dataclass
class FireSafetyResponse:
    evacuation_alert: bool
    sprinklers_active: bool
    warning: str | None = None


class FireSafetySystem:
    @staticmethod
    def evaluate(
        smoke_detected: bool, heat_detected: bool, occupied: bool | None
    ) -> FireSafetyResponse:
        try:
            fire_confirmed = FireDetector.confirm_fire(smoke_detected, heat_detected)
        except ValueError as error:
            return FireSafetyResponse(False, False, str(error))

        if occupied is not None and not isinstance(occupied, bool):
            return FireSafetyResponse(
                fire_confirmed, False, "Occupancy reading must be True, False, or None."
            )

        return FireSafetyResponse(fire_confirmed, fire_confirmed and occupied is False)
