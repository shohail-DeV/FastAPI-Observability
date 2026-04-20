# app/db.py

import time
from metrics import DB_QUERY_LATENCY, DB_QUERY_ERRORS

def fetch_users():
    start = time.time()
    try:
        # simulate DB query
        users = ["user1", "user2"]
        return users
    except Exception:
        DB_QUERY_ERRORS.inc()
        raise
    finally:
        DB_QUERY_LATENCY.labels(operation="select").observe(time.time() - start)