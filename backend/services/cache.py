from hashlib import md5
from task_queue import redis  # same Redis connection the worker uses

def key(prefix: str, payload: str) -> str:
    return f"{prefix}:{md5(payload.encode()).hexdigest()}"

def get_json(k: str):
    v = redis.get(k)
    if not v:
        return None
    import json
    return json.loads(v)

def set_json(k: str, obj, ttl: int = 24 * 3600):
    import json
    redis.setex(k, ttl, json.dumps(obj))
