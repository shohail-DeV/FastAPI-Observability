import time
from starlette.middleware.base import BaseHTTPMiddleware
from metrics import API_REQUESTS, API_LATENCY, ACTIVE_REQUESTS

class MetricsMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        start = time.time()
        ACTIVE_REQUESTS.inc()
        try:
            response = await call_next(request)
            status = response.status_code
        except Exception:
            status = 500
            raise
        finally:
            duration = time.time() - start

            API_REQUESTS.labels(
                method=request.method,
                endpoint=request.url.path,
                status=status
            ).inc()

            API_LATENCY.labels(
                endpoint=request.url.path
            ).observe(duration)

            ACTIVE_REQUESTS.dec()

        return response