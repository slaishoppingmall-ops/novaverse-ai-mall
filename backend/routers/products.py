from fastapi import APIRouter, Query
from typing import Dict
from services.aliexpress import ali_search

router = APIRouter(prefix="/products", tags=["Products"])

@router.get("/ali")
def ali_products(
    q: str = Query(..., description="Search keywords"),
    page: int = Query(1, ge=1),
    limit: int = Query(12, ge=1, le=50),
) -> Dict[str, object]:
    items = ali_search(q, page=page, limit=limit)
    return {"count": len(items), "results": items}

