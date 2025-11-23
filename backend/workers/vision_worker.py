# backend/workers/vision_worker.py
import os, sys
PROJECT_ROOT = os.path.dirname(os.path.dirname(__file__))  # -> ...\ai-shopping-mall
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from rq import SimpleWorker
from task_queue import q, redis

class NoOpDeathPenalty:
    def __init__(self, *a, **k): pass
    def __enter__(self): return self
    def __exit__(self, *a): return False

if __name__ == "__main__":
    print("⚙️  SimpleWorker (Windows, timeouts disabled)")
    w = SimpleWorker([q], connection=redis)
    w.death_penalty_class = NoOpDeathPenalty
    w.work(burst=False)

