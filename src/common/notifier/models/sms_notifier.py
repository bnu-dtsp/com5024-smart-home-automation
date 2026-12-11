from src.common.notifier.exceptions.notification_error import NotificationError
from src.common.notifier.models.notifier import Notifier
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.common.notifier.models.recipient import Recipient


class SMSNotifier(Notifier):
    """SMS notifier sub-class"""

    @staticmethod
    def notify(recipient: Recipient, message: str) -> None:
        if not recipient.phone:
            raise NotificationError("No phone number provided")

        print(f"SMS sent ({recipient.phone}): {message}")

    @staticmethod
    def get_method_label() -> str:
        return "sms"
