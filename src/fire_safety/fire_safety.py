from src.fire_safety.models.fire_safety_response import FireSafetyResponse


class FireDetector:
    @staticmethod
    def confirm_fire(smoke_detected: bool, heat_detected: bool) -> bool:
        if not isinstance(smoke_detected, bool) or not isinstance(heat_detected, bool):
            raise ValueError("Smoke and heat readings must be True or False.")

        return smoke_detected and heat_detected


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

    @staticmethod
    def demo_fire_safety():
        scenarios = {
            "1": ("No confirmed fire", (True, False, False)),
            "2": ("Confirmed fire, home empty", (True, True, False)),
            "3": ("Confirmed fire, home occupied", (True, True, True)),
            "4": ("Confirmed fire, occupancy unknown", (True, True, None)),
        }

        print("Which fire safety scenario would you like to try?")
        for number, (label, _) in scenarios.items():
            print(f"{number}. {label}")

        choice = input("Enter the number of your choice: ").strip()
        scenario = scenarios.get(choice)
        if scenario is None:
            print("Invalid fire safety scenario.")
            return

        label, readings = scenario
        response = FireSafetySystem.evaluate(*readings)
        alert = "On" if response.evacuation_alert else "Off"
        sprinklers = "On" if response.sprinklers_active else "Off"

        print(label)
        print(f"Evacuation alert: {alert}")
        print(f"Sprinklers: {sprinklers}")
