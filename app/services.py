# app/services.py

from metrics import ORDERS_CREATED, PAYMENT_FAILURES

def create_order(payment_success=True):
    ORDERS_CREATED.inc()

    if not payment_success:
        PAYMENT_FAILURES.labels(reason="gateway_error").inc()
        return {"status": "payment_failed"}

    return {"status": "order_created"}