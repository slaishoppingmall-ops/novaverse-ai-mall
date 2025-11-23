from redis import Redis
from rq import Queue

redis = Redis.from_url("redis://localhost:6379/0")
q = Queue("vision", connection=redis)
