# backend/routers/cloth_plaza.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, HttpUrl
from PIL import Image

from services.body_type_engine import download_image, estimate_body_type, vibe_to_style
from services.vision_color import detect_undertone_and_season
from services.outfit_engine import assemble_outfit

router = APIRouter(prefix="/cloth", tags=["Cloth Plaza"])

class ClothAnalyzeIn(BaseModel):
    selfie_url: HttpUrl

class ClothAnalyzeOut(BaseModel):
    undertone: str
    season: str
    body_type: str

@router.post("/analyze", response_model=ClothAnalyzeOut)
def analyze(input: ClothAnalyzeIn):
    try:
        img = download_image(str(input.selfie_url))
        ud = detect_undertone_and_season(img)
        bt = estimate_body_type(img)
        return ClothAnalyzeOut(undertone=ud["undertone"], season=ud["season"], body_type=bt)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Analyze failed: {e}")

class OutfitIn(BaseModel):
    selfie_url: HttpUrl
    vibe: str
    budget: int = 100

@router.post("/outfit")
def outfit(input: OutfitIn):
    try:
        img = download_image(str(input.selfie_url))
        ud = detect_undertone_and_season(img)
        bt = estimate_body_type(img)
        vm = vibe_to_style(input.vibe)
        outfit = assemble_outfit(bt, ud["undertone"], vm, input.budget)
        return {
            "undertone": ud["undertone"],
            "season": ud["season"],
            "body_type": bt,
            "vibe": input.vibe,
            "outfit": outfit
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Outfit failed: {e}")
