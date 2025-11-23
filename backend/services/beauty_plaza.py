# backend/routers/beauty_plaza.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, HttpUrl
import os
from services.beauty_engine_adv import (
    download_image, detect_skin_type, detect_undertone,
    estimate_face_features, makeup_recs, synth_instructor_audio
)

router = APIRouter(prefix="/beauty", tags=["Beauty Plaza"])

class BeautyAnalyzeIn(BaseModel):
    selfie_url: HttpUrl

class BeautyAnalyzeOut(BaseModel):
    undertone: str
    season: str
    skin_type: str
    features: dict

@router.post("/analyze", response_model=BeautyAnalyzeOut)
def analyze(input: BeautyAnalyzeIn):
    try:
        img = download_image(str(input.selfie_url))
        ud = detect_undertone(img)
        st = detect_skin_type(img)
        feats = estimate_face_features(img)
        return BeautyAnalyzeOut(
            undertone=ud["undertone"], season=ud["season"],
            skin_type=st, features=feats
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Beauty analyze failed: {e}")

class BeautyRecIn(BaseModel):
    selfie_url: HttpUrl
    preferred_style: str | None = None

@router.post("/recommend")
def recommend(input: BeautyRecIn):
    try:
        img = download_image(str(input.selfie_url))
        ud = detect_undertone(img)
        st = detect_skin_type(img)
        feats = estimate_face_features(img)
        rec = makeup_recs(ud["undertone"], ud["season"], feats, st)
        return {
            "undertone": ud["undertone"], "season": ud["season"],
            "skin_type": st, "features": feats,
            "products": rec["shades"], "styles": rec["styles"],
            "application_tips": rec["application"]
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Beauty recommend failed: {e}")

class InstructorIn(BaseModel):
    steps_text: str

@router.post("/instructor")
def instructor(input: InstructorIn):
    try:
        os.makedirs("static/tts", exist_ok=True)
        out_path = f"static/tts/makeup_instructor.mp3"
        synth_instructor_audio(input.steps_text, out_path, voice="en-US-JennyNeural")
        return {"audio_url": "/static/tts/makeup_instructor.mp3"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Instructor TTS failed: {e}")
