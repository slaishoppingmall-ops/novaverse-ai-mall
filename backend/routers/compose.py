from fastapi import APIRouter, Query
from typing import List, Dict, Any
from sqlmodel import Session, select
from db import engine
from models import Product

# Simple TF-IDF suggester over product title + brand + category
try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import linear_kernel
    USE_SK = True
except Exception:
    USE_SK = False

router = APIRouter(prefix="/compose", tags=["AI Compose"])

def _product_text(p: Product) -> str:
    fields = [p.title or "", p.brand or "", p.category or ""]
    return " ".join(str(x) for x in fields).lower()

@router.get("/outfits")
def suggest_outfits(
    vibe: str = Query(..., description="e.g. 'y2k winter clean neutral boots'"),
    limit: int = 8,
) -> Dict[str, Any]:
    """Return up to `limit` products matching the vibe (proxy for outfit candidates)."""
    with Session(engine) as s:
        products: List[Product] = s.exec(select(Product)).all()

    if not products:
        return {"items": [], "vibe": vibe, "note": "no catalog items"}

    corpus = [_product_text(p) for p in products]
    if USE_SK:
        vec = TfidfVectorizer(ngram_range=(1,2), min_df=1)
        X = vec.fit_transform(corpus + [vibe.lower()])
        sim = linear_kernel(X[-1], X[:-1]).flatten()  # similarities to each product
    else:
        # trivial fallback: word overlap score
        q = set(vibe.lower().split())
        sim = []
        for text in corpus:
            sim.append(len(q.intersection(set(text.split()))) / (len(q) + 1e-9))

    # rank
    ranked_idxs = sorted(range(len(products)), key=lambda i: sim[i], reverse=True)
    top = [products[i] for i in ranked_idxs[:limit]]

    # (Optional) very light diversity: ensure different categories near top
    seen_cat = set()
    diversified = []
    for p in top:
        if p.category not in seen_cat:
            diversified.append(p)
            seen_cat.add(p.category)
    for p in top:
        if p not in diversified:
            diversified.append(p)
    diversified = diversified[:limit]

    # return plain dicts (sqlmodel models are JSON-able if configured; else map)
    def to_dict(p: Product):
        return {
            "id": p.id,
            "title": p.title,
            "image": p.image,
            "price": p.price,
            "currency": p.currency,
            "category": p.category,
            "brand": p.brand,
            "offer_url": p.offer_url,
        }

    return {"items": [to_dict(p) for p in diversified], "vibe": vibe}
