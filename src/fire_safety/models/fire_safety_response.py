from dataclasses import dataclass


@dataclass
class FireSafetyResponse:
    evacuation_alert: bool
    sprinklers_active: bool
    warning: str | None = None
