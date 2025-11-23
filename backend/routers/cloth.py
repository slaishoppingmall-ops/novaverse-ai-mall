# routers/cloth.py
from fastapi import APIRouter
from pydantic import BaseModel, HttpUrl
from typing import Literal

router = APIRouter(prefix="/cloth", tags=["Cloth Plaza"])

class AnalyzeIn(BaseModel):
    selfie_url: HttpUrl

class OutfitIn(BaseModel):
    selfie_url: HttpUrl
    vibe: Literal["streetwear","y2k","grunge","emo","minimal","classic"] = "streetwear"
    budget: int = 100

@router.post("/analyze")
def analyze(inp: AnalyzeIn):
    # mock: return “detected” undertone/body-type
    return {
        "face": {"undertone": "neutral-warm", "tone": "medium"},
        "body": {"type": "rectangle", "height_cm": 166},
        "notes": "Mock analysis ok"
    }

@router.post("/outfit")
def outfit(inp: OutfitIn):
    # mock: simple rule-based picks
    picks = [
        {"item":"oversized zip hoodie","color":"charcoal","price":39},
        {"item":"cargo pants","color":"black","price":49},
        {"item":"chunky sneakers","color":"white","price":69}
    ]
    total = sum(p["price"] for p in picks)
    return {
        "vibe": inp.vibe, "budget": inp.budget, "total": total,
        "fits": picks, "tryon_preview": "/static/selfies/me.png"
    }
