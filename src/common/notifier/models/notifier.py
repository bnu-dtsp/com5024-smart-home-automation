from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.common.notifier.models.recipient import Recipient


class Notifier(ABC):
    """Base class for all notification services."""

    @staticmethod
    @abstractmethod
    def notify(recipient: Recipient, message: str) -> None:
        pass

    @staticmethod
    @abstractmethod
    def get_method_label() -> str:
        pass
