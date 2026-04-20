# app/jobs.py

from metrics import JOB_PROCESSED

def process_job(success=True):
    if success:
        JOB_PROCESSED.labels(status="success").inc()
    else:
        JOB_PROCESSED.labels(status="failure").inc()