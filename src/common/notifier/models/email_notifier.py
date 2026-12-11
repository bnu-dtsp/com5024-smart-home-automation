from src.common.notifier.exceptions.notification_error import NotificationError
from src.common.notifier.models.notifier import Notifier
from src.common.notifier.models.recipient import Recipient


class EmailNotifier(Notifier):
    """Email notifier sub-class"""

    @staticmethod
    def notify(recipient: Recipient, message: str) -> None:
        if not recipient.email:
            raise NotificationError("No email address provided")

        print(f"Email sent ({recipient.email}): {message}")

    @staticmethod
    def get_method_label() -> str:
        return "email"
