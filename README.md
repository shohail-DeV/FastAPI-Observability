# 🚀 FastAPI Observability with Prometheus & Grafana

Small FastAPI app that exposes **custom Prometheus metrics** and ships with a ready-to-run **Prometheus + Grafana** stack via Docker Compose.

## What’s inside

- **FastAPI app** (port **8000**)
  - Business / auth / data / dependency / async layer sample functions
  - `GET /metrics` endpoint for Prometheus scraping
  - HTTP middleware that instruments every request
- **Prometheus** (port **9090**) scraping the app every 5s
- **Grafana** (port **3000**) pre-provisioned with a Prometheus datasource

## Quickstart (Docker Compose)

From the repo root:

```bash
docker compose up --build
```

Then open:

- **App**: `http://localhost:8000`
- **Prometheus**: `http://localhost:9090`
- **Grafana**: `http://localhost:3000` (default login is typically `admin` / `admin` unless you’ve configured otherwise)

## Run locally (without Docker)

```bash
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .\.venv\Scripts\Activate.ps1
pip install -r app/requirements.txt
uvicorn main:app --app-dir app --reload --port 8000
```

Metrics will be available at `http://localhost:8000/metrics`.

## API endpoints (and how to trigger metrics)

- **GET `/`**
  - Health-style endpoint.

- **POST `/login?success=true|false`**
  - `success=true` increments `login_success_total`
  - `success=false` increments `login_failure_total{reason="invalid_credentials"}`

- **GET `/users`**
  - Simulates a DB select and observes `db_query_latency_seconds{operation="select"}`
  - (If an exception occurred) would increment `db_query_errors_total`

- **POST `/order?success=true|false`**
  - Always increments `orders_created_total`
  - If `success=false` increments `payment_failures_total{reason="gateway_error"}`

- **POST `/external?success=true|false`**
  - If `success=false` increments `external_api_failures_total{service="payment_gateway"}` and raises an exception

- **POST `/job?success=true|false`**
  - `success=true` increments `jobs_processed_total{status="success"}`
  - `success=false` increments `jobs_processed_total{status="failure"}`

- **GET `/metrics`**
  - Exposes Prometheus metrics for scraping.

### Example calls

```bash
curl -X POST "http://localhost:8000/login?success=true"
curl -X POST "http://localhost:8000/login?success=false"
curl "http://localhost:8000/users"
curl -X POST "http://localhost:8000/order?success=true"
curl -X POST "http://localhost:8000/order?success=false"
curl -X POST "http://localhost:8000/external?success=false"
curl -X POST "http://localhost:8000/job?success=true"
curl -X POST "http://localhost:8000/job?success=false"
curl "http://localhost:8000/metrics"
```

## Custom metrics catalog

All metrics are defined in `app/metrics.py`.

### API Layer

- **`api_requests_total`** (Counter)
  - **Labels**: `method`, `endpoint`, `status`
  - **Emitted by**: `app/middleware.py` for every request
  - **Meaning**: Total HTTP requests by method/path/status code.

- **`api_request_latency_seconds`** (Histogram)
  - **Labels**: `endpoint`
  - **Emitted by**: `app/middleware.py` for every request
  - **Buckets**: `[0.1, 0.3, 0.5, 1, 2, 5]` seconds
  - **Meaning**: End-to-end request latency per endpoint.

- **`api_active_requests`** (Gauge)
  - **Labels**: none
  - **Emitted by**: `app/middleware.py`
  - **Meaning**: In-flight requests (incremented on entry, decremented on exit).

### Business Layer

- **`orders_created_total`** (Counter)
  - **Labels**: none
  - **Emitted by**: `app/services.py` (`create_order`)
  - **Meaning**: Total orders created attempts.

- **`payment_failures_total`** (Counter)
  - **Labels**: `reason`
  - **Emitted by**: `app/services.py` (`create_order`)
  - **Meaning**: Payment failures by reason (currently `gateway_error`).

### Auth Layer

- **`login_success_total`** (Counter)
  - **Labels**: none
  - **Emitted by**: `app/main.py` (`POST /login`)
  - **Meaning**: Successful login count.

- **`login_failure_total`** (Counter)
  - **Labels**: `reason`
  - **Emitted by**: `app/main.py` (`POST /login`)
  - **Meaning**: Failed login count by reason (currently `invalid_credentials`).

### Data Layer

- **`db_query_latency_seconds`** (Histogram)
  - **Labels**: `operation`
  - **Emitted by**: `app/db.py` (`fetch_users`)
  - **Meaning**: Database query latency by operation (currently `select`).

- **`db_query_errors_total`** (Counter)
  - **Labels**: none
  - **Emitted by**: `app/db.py` (`fetch_users`) on exceptions
  - **Meaning**: Total DB query errors.

### Dependency Layer

- **`external_api_failures_total`** (Counter)
  - **Labels**: `service`
  - **Emitted by**: `app/external.py` (`call_payment_gateway`) on failure
  - **Meaning**: External dependency/API failures by service (currently `payment_gateway`).

### Async Layer

- **`jobs_processed_total`** (Counter)
  - **Labels**: `status`
  - **Emitted by**: `app/jobs.py` (`process_job`)
  - **Meaning**: Jobs processed by outcome (`success` / `failure`).

## Notes

- Prometheus scrape config lives in `prometheus/prometheus.yml` and targets `app:8000`.
- Grafana datasource provisioning is in `grafana/provisioning/datasources/datasource.yml`.
- If you want dashboards auto-loaded, add a dashboard JSON and mount it to `/var/lib/grafana/dashboards` (the current provisioning references that path).

