from src.billing_handler import process_billing_event, get_account_balance


def test_process_valid_event():
    event = {"account_id": "acc-123", "amount": 50.0, "currency": "USD"}
    result = process_billing_event(event)
    assert result["status"] == "processed"
    assert result["amount"] == 50.0


def test_process_invalid_amount():
    event = {"account_id": "acc-123", "amount": -10}
    result = process_billing_event(event)
    assert result["status"] == "rejected"


def test_get_balance():
    balance = get_account_balance("acc-123")
    assert balance == 100.00
