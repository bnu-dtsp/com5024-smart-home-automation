from src.common.notifier.models.notifier import Notifier
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.common.notifier.models.recipient import Recipient


class PushNotifier(Notifier):
    """Push notifier sub-class"""

    @staticmethod
    def notify(recipient: Recipient, message: str) -> None:
        print(f"Push notification sent ({recipient.name}): {message}")

    @staticmethod
    def get_method_label() -> str:
        return "push"
