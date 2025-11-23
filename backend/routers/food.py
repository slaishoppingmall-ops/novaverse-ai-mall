from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import os

router = APIRouter(prefix="/food", tags=["food"])

FSQ_KEY = os.getenv("FOURSQUARE_API_KEY")

class FoodReq(BaseModel):
    lat: float
    lng: float
    query: str = "spicy"
    budget_chf: float = 20
    radius_m: int = 2500


@router.post("/nearby")
def nearby(req: FoodReq):
    # -------- DEMO MODE -----------
    if not FSQ_KEY:
        return {
            "cards": [
                {
                    "title": "Mock Ramen Place 🍜",
                    "subtitle": "Bahnhofstrasse 12, St. Gallen",
                    "image": "https://picsum.photos/600/400?random=1",
                    "badges": ["≤ 20.00 CHF", "🌶️ spicy"],
                    "cta_primary": {"label": "Order", "href": "#"}
                },
                {
                    "title": "Demo Thai Express",
                    "subtitle": "Zürcherstrasse 8, St. Gallen",
                    "image": "https://picsum.photos/600/400?random=2",
                    "badges": ["≤ 18.50 CHF", "🌶️🌶️"],
                    "cta_primary": {"label": "See Menu", "href": "#"}
                }
            ]
        }
    # --------------------------------
    # (Later you’ll add real Foursquare API call here)
