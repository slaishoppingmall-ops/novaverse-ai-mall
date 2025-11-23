# backend/services/ali_ingest.py
from typing import Any, Dict
from sqlmodel import Session, select

from models import Product
from services.aliexpress import search_products, generate_promo_link

async def upsert_ali_keyword(session: Session, keyword: str, pages: int = 1):
    for page in range(1, pages + 1):
        items: list[Dict[str, Any]] = await search_products(keyword, page=page, size=40)
        for it in items:
            sku = it.get("sku")
            if not sku:
                continue
            deep = await generate_promo_link(it.get("url", ""))

            row = session.exec(
                select(Product).where(Product.source == "aliexpress", Product.sku == sku)
            ).first()

            if row:
                row.title = it.get("title", row.title)
                row.category = it.get("category", row.category)
                row.price = it.get("price", row.price)
                row.currency = it.get("currency", row.currency)
                row.image = it.get("image", row.image)
                row.url = it.get("url", row.url)
                row.deep_link = deep or row.deep_link
                row.rating = it.get("rating", row.rating)
                row.meta = it.get("meta", row.meta)
            else:
                session.add(Product(
                    source="aliexpress",
                    sku=sku,
                    title=it.get("title", ""),
                    category=it.get("category", "General"),
                    price=float(it.get("price", 0.0)),
                    currency=it.get("currency", "USD"),
                    image=it.get("image"),
                    url=it.get("url", ""),
                    deep_link=deep or it.get("url", ""),
                    rating=float(it.get("rating", 0.0)),
                    meta=it.get("meta", {}),
                ))
    session.commit()   # ✅ sync commit (NO await)

