from fastapi import APIRouter
from pydantic import BaseModel
import os

router = APIRouter(prefix="/travel", tags=["travel"])

KIWI_KEY = os.getenv("KIWI_API_KEY")


class TripReq(BaseModel):
    origin: str = "ZRH"
    date_from: str = "10/12/2025"
    date_to: str = "30/12/2025"
    budget_chf: float = 300
    limit: int = 3


@router.post("/budget")
def budget(req: TripReq):
    # ---------- DEMO MODE -----------
    if not KIWI_KEY:
        return {
            "cards": [
                {
                    "title": "ZRH → Lisbon 🇵🇹",
                    "subtitle": "Round trip 95 CHF",
                    "image": "https://picsum.photos/600/330?random=11",
                    "badges": ["Sunny 27°C"],
                    "cta_primary": {"label": "Book demo flight", "href": "#"},
                },
                {
                    "title": "ZRH → Athens 🇬🇷",
                    "subtitle": "Round trip 120 CHF",
                    "image": "https://picsum.photos/600/330?random=12",
                    "badges": ["Beach vibe 29°C"],
                    "cta_primary": {"label": "Book demo flight", "href": "#"},
                },
            ]
        }
    # --------------------------------
    # (Later: real Kiwi API call here)
