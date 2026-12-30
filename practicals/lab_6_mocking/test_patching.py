from unittest.mock import Mock, patch
from . import notifications, report_clock

def test_notification_without_mail_service():
    with patch.object(notifications, "send_email", return_value=True) as send:
        assert notifications.notify_user("student@example.org") == "Notified student@example.org"
        send.assert_called_once_with("student@example.org", "Welcome!")

@patch.object(report_clock, "get_year", return_value=2031)
def test_report_name(mock_year):
    assert report_clock.report_name() == "Report-2031"
    mock_year.assert_called_once()

def test_frozen_timestamp():
    with patch.object(report_clock.time, "time", return_value=1234567.8):
        assert report_clock.get_timestamp() == 1234567

def test_mock_call_verification():
    logger = Mock()
    logger.save("first")
    logger.save("second")
    logger.save.assert_called()
    logger.save.assert_called_with("second")
    assert logger.save.call_count == 2
