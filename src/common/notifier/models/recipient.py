from enum import StrEnum

from src.common.notifier.models.notifier import Notifier
from src.common.notifier.models.push_notifier import PushNotifier


class RecipientRole(StrEnum):
    HOMEOWNER = "homeowner"
    FAMILY = "family"
    ARC = "arc"


class Recipient:
    name: str
    role: RecipientRole
    email: str
    phone: str
    preferred_channel: type[Notifier]

    def __init__(self, name: str, role: RecipientRole, email: str = "", phone: str = "", preferred_channel: type[Notifier] = PushNotifier):
        self.name = name
        self.role = role
        self.email = email
        self.phone = phone
        self.preferred_channel = preferred_channel
