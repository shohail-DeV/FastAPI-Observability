from fastapi import FastAPI
from fastapi.responses import Response
from prometheus_client import generate_latest
from db import fetch_users
from external import call_payment_gateway
from services import create_order
from jobs import process_job
from middleware import MetricsMiddleware
from metrics import LOGIN_SUCCESS, LOGIN_FAILURE

app = FastAPI()
app.add_middleware(MetricsMiddleware)

@app.get("/")
def root():
    return {"message": "App is running"}

@app.post("/login")
def login(success: bool = True):
    if success:
        LOGIN_SUCCESS.inc()
        return {"status": "success"}
    else:
        LOGIN_FAILURE.labels(reason="invalid_credentials").inc()
        return {"status": "failed"}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")

@app.get("/users")
def users():
    return fetch_users()

@app.post("/order")
def order(success: bool = True):
    return create_order(payment_success=success)

@app.post("/external")
def external(success: bool = True):
    try:
        call_payment_gateway(success)
        return {"status": "ok"}
    except:
        return {"status": "failed"}

@app.post("/job")
def job(success: bool = True):
    process_job(success)
    return {"status": "processed"}