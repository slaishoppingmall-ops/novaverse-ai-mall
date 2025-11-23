from fastapi import APIRouter
from pydantic import BaseModel
from services import sadtalker_runner

router = APIRouter(prefix="/glamhead", tags=["GlamHead"])

class GlamHeadSayIn(BaseModel):
    selfie_url: str
    text: str
    voice: str | None = None

@router.post("/say")
def glamhead_say(payload: GlamHeadSayIn):
    mp4_path = sadtalker_runner.make_talking_video(
        selfie_url=payload.selfie_url,
        text=payload.text,
        voice=payload.voice,
    )
    # return a URL your frontend can fetch (assuming StaticFiles mounted at /uploads)
    video_url = "/" + mp4_path.replace("\\", "/")
    return {"ok": True, "video_url": video_url}

