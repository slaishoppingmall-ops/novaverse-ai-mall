# backend/workers/mirror_jobs.py
from services.mirror import make_talking_head   # ✅ absolute import

def talking_head(payload: dict):
    return make_talking_head(payload["selfie_url"], payload["text"])
