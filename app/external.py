# app/external.py

import time
from metrics import EXTERNAL_API_FAILURES

def call_payment_gateway(success=True):
    if not success:
        EXTERNAL_API_FAILURES.labels(service="payment_gateway").inc()
        raise Exception("Payment API failed")