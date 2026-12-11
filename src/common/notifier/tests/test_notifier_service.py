from src.common.notifier.models.email_notifier import EmailNotifier
from src.common.notifier.models.sms_notifier import SMSNotifier
from src.common.notifier.notifier_service import NotifierService
from src.common.notifier.models.recipient import Recipient, RecipientRole

def test_default_notifier_method():
    recipient = Recipient("Bob Ross", RecipientRole.HOMEOWNER, "bob.ross@legend.com", "07123 456789")
    notifier = NotifierService()
    result = notifier.notify(recipient, "Test message")

    assert result["status"] and result["method"] == "push"

def test_custom_method():
    recipient = Recipient("Bob Ross", RecipientRole.HOMEOWNER, "bob.ross@legend.com", "07123 456789", EmailNotifier)
    notifier = NotifierService()
    result = notifier.notify(recipient, "Test message")

    assert result["status"] and result["method"] == "email"

def test_fallback_on_invalid_method_data():
    recipient = Recipient("Bob Ross", RecipientRole.HOMEOWNER, "", "07123 456789", EmailNotifier)
    notifier = NotifierService()
    result = notifier.notify(recipient, "Test message")

    # Should fallback to default method when email fails
    assert result["status"] and result["method"] == "push"

def test_fails_with_no_valid_methods():
    recipient = Recipient("Bob Ross", RecipientRole.HOMEOWNER, "", "", EmailNotifier)
    notifier = NotifierService([EmailNotifier, SMSNotifier])
    result = notifier.notify(recipient, "Test message")

    assert not result["status"]
