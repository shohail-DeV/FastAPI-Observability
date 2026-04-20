from prometheus_client import Counter, Histogram, Gauge

API_REQUESTS = Counter(
    "api_requests_total", "Total API requests",
    ["method", "endpoint", "status"]
)
# ADD if not already present

# DB
DB_QUERY_LATENCY = Histogram(
    "db_query_latency_seconds",
    "Database query latency",
    ["operation"]
)

DB_QUERY_ERRORS = Counter(
    "db_query_errors_total",
    "Database query errors"
)

# External API
EXTERNAL_API_FAILURES = Counter(
    "external_api_failures_total",
    "External API failures",
    ["service"]
)

# Business
ORDERS_CREATED = Counter(
    "orders_created_total",
    "Orders created"
)

PAYMENT_FAILURES = Counter(
    "payment_failures_total",
    "Payment failures",
    ["reason"]
)

# Jobs
JOB_PROCESSED = Counter(
    "jobs_processed_total",
    "Jobs processed",
    ["status"]
)
API_LATENCY = Histogram(
    "api_request_latency_seconds", "API request latency",
    ["endpoint"], buckets=[0.1, 0.3, 0.5, 1, 2, 5]
)

ACTIVE_REQUESTS = Gauge(
    "api_active_requests", "Number of active requests"
)

LOGIN_SUCCESS = Counter("login_success_total", "Successful logins")
LOGIN_FAILURE = Counter("login_failure_total", "Failed logins", ["reason"])