# backend/routers/ali.py
from fastapi import APIRouter, Depends, Query
from sqlmodel import Session, select

from db import get_session   # should yield a sqlmodel.Session
from models import Product
from services.ali_ingest import upsert_ali_keyword

router = APIRouter(prefix="/ali", tags=["AliExpress"])

@router.post("/import")
async def import_by_keyword(
    q: str = Query(..., description="keyword"),
    pages: int = 1,
    session: Session = Depends(get_session),
):
    await upsert_ali_keyword(session, q, pages)
    return {"status": "ok", "keyword": q, "pages": pages}

@router.get("/products")
def list_ali_products(limit: int = 40, session: Session = Depends(get_session)):
    rows = session.exec(
        select(Product).where(Product.source == "aliexpress").limit(min(limit, 100))
    ).all()
    return [{
        "id": r.id,
        "title": r.title,
        "image": r.image,
        "price": r.price,
        "currency": r.currency,
        "deep_link": r.deep_link,
        "category": r.category,
    } for r in rows]

