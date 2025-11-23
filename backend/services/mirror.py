from fastapi import APIRouter
from pydantic import BaseModel, HttpUrl
from typing import Dict, Any
import os, uuid
from services import sadtalker_runner  # we will implement this in Step 2

router = APIRouter(prefix="/character", tags=["mirror"])

class SpeakIn(BaseModel):
    selfie_url: HttpUrl
    text: str

SYNC_JOBS: Dict[str, Dict[str, Any]] = {}

@router.post("/speak")
def speak(input: SpeakIn):
    # generate video via SadTalker runner (returns absolute path on disk)
    mp4_path = sadtalker_runner.make_talking_video(
        selfie_url=str(input.selfie_url),
        text=input.text,
    )

    # map absolute path under /static → public URL
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    static_dir = os.path.join(base, "static")
    public_url = None
    if mp4_path.startswith(static_dir):
        rel = mp4_path[len(static_dir):].replace("\\", "/").lstrip("/")
        public_url = f"/static/{rel}"

    job_id = f"sync-{uuid.uuid4().hex[:10]}"
    SYNC_JOBS[job_id] = {"video_path": mp4_path, "url": public_url}
    return {"job_id": job_id, "mode": "sync"}

@router.get("/speak/{job_id}")
def speak_result(job_id: str):
    r = SYNC_JOBS.get(job_id)
    return {"status": "done" if r else "pending", "result": r}




