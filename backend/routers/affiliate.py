from fastapi import APIRouter, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from typing import Optional, Dict, Any
from services import affiliate as svc

router = APIRouter(prefix="/affiliate", tags=["Affiliate"])

class AffiliateIn(BaseModel):
    url: str
    title: Optional[str] = None
    image: Optional[str] = None
    price: Optional[float] = None
    currency: Optional[str] = None

class ResolveOut(BaseModel):
    slug: str
    title: Optional[str] = None
    image: Optional[str] = None
    price: Optional[float] = None
    currency: Optional[str] = None
    buy_url: str

SLUG_MAP: Dict[str, Dict[str, Any]] = {}

@router.post("/resolve", response_model=ResolveOut)
def resolve(payload: AffiliateIn):
    try:
        final_url = svc.resolve_affiliate(payload.url)
    except Exception:
        final_url = payload.url
    slug = str(len(SLUG_MAP) + 1)
    SLUG_MAP[slug] = {"final_url": final_url, "meta": payload.model_dump()}
    return ResolveOut(slug=slug, buy_url=f"/go/{slug}", **payload.model_dump())

@router.get("/go/{slug}")
def go(slug: str):
    row = SLUG_MAP.get(slug)
    if not row:
        raise HTTPException(404, "Link expired")
    return RedirectResponse(row["final_url"], status_code=302)
from fastapi import APIRouter, Query
import os

router = APIRouter(prefix="/affiliate", tags=["affiliate"])
BASE = os.getenv("AFFILIATE_BASE", "https://example.com/aff")

@router.get("/resolve")
def resolve(prov: str = Query(...), id: str = Query(...)):
    # For now just return a composed deeplink; later you can sign, add UTM, etc.
    return {"href": f"{BASE}/{prov}/{id}"}


