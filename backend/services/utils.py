# backend/workers/utils.py
from rq.job import Job
from redis import Redis
import os

redis = Redis.from_url(os.getenv("REDIS_URL", "redis://localhost:6379/0"))

def result_of(job_id: str):
    try:
        job = Job.fetch(job_id, connection=redis)
        if job.is_finished:
            return True, job.result
        if job.is_failed:
            return True, {"error": str(job.exc_info)}
        return False, None
    except Exception as e:
        return True, {"error": str(e)}
