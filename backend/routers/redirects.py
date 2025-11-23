from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from store import OFFERS  # <— import from store (no db.load_products here)

router = APIRouter(prefix="/offers", tags=["offers"])

class ClickResponse(BaseModel):
    redirect_url: str

@router.post("/{offer_id}/click", response_model=ClickResponse)
def register_click(offer_id: str):
    offer = OFFERS.get(offer_id)
    if not offer:
        raise HTTPException(404, "Offer not found")
    offer.clicks += 1
    return ClickResponse(redirect_url=offer.affiliate_url)
