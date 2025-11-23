# routers/beauty_plaza.py (excerpt)
from pydantic import BaseModel
from fastapi import APIRouter
from services.tts_edge import make_instructor_mp3

router = APIRouter(prefix="/beauty", tags=["beauty"])

class InstructorIn(BaseModel):
    steps_text: str
    voice: str | None = None
    style: str | None = None
    rate: str | None = None
    pitch: str | None = None

@router.post("/instructor")
def instructor_tts(input: InstructorIn):
    audio_url = make_instructor_mp3(
        text=input.steps_text,
        voice=input.voice or "en-US-JennyNeural",
        style=input.style or "chat",
        rate=input.rate or "+6%",
        pitch=input.pitch or "+2Hz",
    )
    return {"audio_url": audio_url}

