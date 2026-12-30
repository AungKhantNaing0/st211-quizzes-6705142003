import pytest
from unittest.mock import Mock, patch
from .payment import OrderProcessor, PaymentGateway, charge_with_retry

def test_order_returns_receipt_and_charges_once():
    gateway = Mock(spec=PaymentGateway)
    gateway.charge.return_value = "RECEIPT-021"
    assert OrderProcessor(gateway).process(280) == "Order processed: RECEIPT-021"
    gateway.charge.assert_called_once_with(280)

def test_invalid_order_never_charges():
    gateway = Mock(spec=PaymentGateway)
    with pytest.raises(ValueError):
        OrderProcessor(gateway).process(0)
    gateway.charge.assert_not_called()

def test_gateway_error_reaches_caller():
    gateway = Mock(spec=PaymentGateway)
    gateway.charge.side_effect = ConnectionError("offline")
    with pytest.raises(ConnectionError):
        OrderProcessor(gateway).process(50)

def test_patch_gateway_method():
    with patch.object(PaymentGateway, "charge", return_value="OK") as charge:
        assert OrderProcessor(PaymentGateway()).process(75) == "Order processed: OK"
        charge.assert_called_once_with(75)

def test_retry_succeeds_after_two_failures():
    gateway = Mock(spec=PaymentGateway)
    gateway.charge.side_effect = [ConnectionError(), ConnectionError(), "DONE"]
    assert charge_with_retry(gateway, 120) == "DONE"
    assert gateway.charge.call_count == 3

def test_retry_stops_after_limit():
    gateway = Mock(spec=PaymentGateway)
    gateway.charge.side_effect = ConnectionError("offline")
    with pytest.raises(ConnectionError):
        charge_with_retry(gateway, 120, max_attempts=2)
    assert gateway.charge.call_count == 2

def test_no_retry_needed_for_success():
    gateway = Mock(spec=PaymentGateway)
    gateway.charge.return_value = "OK"
    assert charge_with_retry(gateway, 40) == "OK"
    gateway.charge.assert_called_once_with(40)

def test_invalid_retry_limit():
    gateway = Mock(spec=PaymentGateway)
    with pytest.raises(ValueError):
        charge_with_retry(gateway, 40, max_attempts=0)
    gateway.charge.assert_not_called()
