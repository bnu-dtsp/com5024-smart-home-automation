from typing import TypedDict, Optional, NotRequired

from src.common.notifier.exceptions.notification_error import NotificationError
from src.common.notifier.models.email_notifier import EmailNotifier
from src.common.notifier.models.notifier import Notifier
from src.common.notifier.models.push_notifier import PushNotifier
from src.common.notifier.models.recipient import Recipient
from src.common.notifier.models.sms_notifier import SMSNotifier


class NotifierServiceResponse(TypedDict):
    status: bool
    method: NotRequired[str]


class NotifierService:
    channels: list[type[Notifier]]

    def __init__(self, channels: Optional[list[type[Notifier]]] = None):
        if channels is None:
            channels = [PushNotifier, EmailNotifier, SMSNotifier]
        self.channels = channels

    def notify(self, recipient: Recipient, message: str) -> NotifierServiceResponse:
        channel_order = self.channels.copy()
        if recipient.preferred_channel:
            if recipient.preferred_channel in channel_order:
                channel_order.remove(recipient.preferred_channel)
            channel_order.insert(0, recipient.preferred_channel)

        method = ""
        for channel in channel_order:
            try:
                channel.notify(recipient, message)
                method = channel.get_method_label()
                break
            except NotificationError as e:
                print(f"Failed to send {channel.get_method_label()}: {e}")
                print("Moving on to next channel")
        if not method:
            print(f"No more channels to try, notification failed.")
            return { "status": False }

        return {
            "status": True,
            "method": method
        }