# routers/beauty.py
from fastapi import APIRouter
from pydantic import BaseModel, HttpUrl
from services.tts_edge import synth_to_file_sync

router = APIRouter(prefix="/beauty", tags=["Beauty Plaza"])

class AnalyzeIn(BaseModel):
    selfie_url: HttpUrl

class RecommendIn(BaseModel):
    selfie_url: HttpUrl

class InstructorIn(BaseModel):
    steps_text: str

@router.post("/analyze")
def analyze(inp: AnalyzeIn):
    # mock: tone/type/features
    return {
        "tone": "medium",
        "undertone": "neutral-warm",
        "type": "combination",
        "features": {"eyes":"almond","brows":"straight","lips":"full"},
    }

@router.post("/recommend")
def recommend(inp: RecommendIn):
    # mock products/colors/styles
    return {
        "base": {"shade":"medium 3N","finish":"natural"},
        "blush": {"tone":"peach","placement":"high-cheek"},
        "eyes": {"palette":"warm bronze","liner":"soft brown"},
        "lips": {"color":"coral"},
        "styles": ["clean girl","soft glam"],
    }

@router.post("/instructor")
def instructor(inp: InstructorIn):
    url = synth_to_file_sync(inp.steps_text)
    return {"audio_url": url}

