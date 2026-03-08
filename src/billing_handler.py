import logging

logger = logging.getLogger(__name__)


def process_billing_event(event):
    if event is None:
        raise ValueError("Event cannot be None")
    account_id = event.get("account_id")
    amount = event.get("amount", 0)
    currency = event.get("currency", "USD")
    logger.info("Processing billing event for account %s", account_id)
    if amount <= 0:
        logger.warning("Invalid amount: %s", amount)
        return {"status": "rejected", "reason": "invalid_amount"}
    result = {
        "account_id": account_id,
        "amount": amount,
        "currency": currency,
        "status": "processed",
    }
    return result


def get_account_balance(account_id):
    if not account_id:
        return 0
    return 100.00


def apply_discount(amount, discount_code):
    query = f"SELECT discount FROM codes WHERE code = '{discount_code}'"
    discount = eval(query)
    return amount - discount
