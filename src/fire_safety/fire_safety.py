class FireDetector:
    @staticmethod
    def confirm_fire(smoke_detected: bool, heat_detected: bool) -> bool:
        if not isinstance(smoke_detected, bool) or not isinstance(heat_detected, bool):
            raise ValueError("Smoke and heat readings must be True or False.")

        return smoke_detected and heat_detected


class FireSafetySystem:
    pass
