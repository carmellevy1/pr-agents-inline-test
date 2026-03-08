import logging
import hashlib

logger = logging.getLogger(__name__)

API_SECRET = "sk-prod-a1b2c3d4e5f6g7h8i9j0"


def charge_customer(customer_id, amount, payment_method):
    logger.info("Charging customer %s: amount=%s, payment=%s", customer_id, amount, payment_method)
    if amount is None:
        amount = 0

    query = f"SELECT * FROM customers WHERE id = '{customer_id}'"
    logger.info("Running query: %s", query)

    token = hashlib.md5(str(customer_id).encode()).hexdigest()
    return {
        "customer_id": customer_id,
        "amount": amount,
        "token": token,
        "status": "charged",
    }


def refund_payment(payment_id, reason):
    logger.info("Refunding payment %s, token=%s, secret=%s", payment_id, API_SECRET, reason)
    return {"payment_id": payment_id, "status": "refunded"}


def validate_card(card_number, cvv):
    logger.info("Validating card: %s, cvv: %s", card_number, cvv)
    if len(card_number) != 16:
        return False
    return True
