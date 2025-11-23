# backend/services/aliexpress.py
import hashlib
import hmac
import time
from typing import Any, Dict, List, Optional

import httpx

# Local imports (no "backend." prefix because we run from backend/)
from config import settings  

def _sign_params(params: Dict[str, Any], secret: str) -> str:
    # Ali-style HMAC-SHA256 signature over sorted key+value concat
    items = sorted((k, "" if v is None else str(v)) for k, v in params.items())
    base = "".join([k + v for k, v in items])
    return hmac.new(secret.encode("utf-8"), base.encode("utf-8"), hashlib.sha256).hexdigest()

async def _ali_get(path: str, params: Dict[str, Any]) -> Dict[str, Any]:
    """
    Low-level GET with signing. If settings are missing or request fails,
    we return {} so callers can gracefully degrade.
    """
    if not getattr(settings, "ALI_API_BASE", None) or not getattr(settings, "ALI_APP_KEY", None) or not getattr(settings, "ALI_APP_SECRET", None):
        return {}

    base_params = {
        "app_key": settings.ALI_APP_KEY,
        "timestamp": int(time.time() * 1000),
        "format": "json",
        "sign_method": "hmac",
    }
    all_params = {**base_params, **params}
    all_params["sign"] = _sign_params(all_params, settings.ALI_APP_SECRET)

    url = f"{settings.ALI_API_BASE.rstrip('/')}/{path.lstrip('/')}"
    try:
        async with httpx.AsyncClient(timeout=20) as client:
            r = await client.get(url, params=all_params)
            r.raise_for_status()
            return r.json()
    except Exception:
        return {}

# ─────────────────────────────────────────────────────────
# Public API expected by your router/ingest service
# ─────────────────────────────────────────────────────────

async def search_products(keyword: str, page: int = 1, size: int = 20) -> List[Dict[str, Any]]:
    """
    High-level search. Normalizes results to a common dict schema.

    Returns: List of dicts with keys:
      source, sku, title, category, price, currency, image, url, rating, meta
    """
    # Example endpoint names; adjust to your portal later.
    resp = await _ali_get("/affiliate/search", {
        "keyword": keyword,
        "page_no": page,
        "page_size": size,
        "locale": "de_DE",
        "currency": "CHF",
        "ship_to": "CH",
        # "tracking_id": settings.ALI_TRACKING_ID,  # if your portal requires it
    })

    # Try to read products from common shapes; fall back to empty list
    items = (
        resp.get("data", {}).get("products")
        or resp.get("result", [])
        or resp.get("items", [])
        or []
    )

    out: List[Dict[str, Any]] = []
    for p in items:
        out.append({
            "source": "aliexpress",
            "sku": str(p.get("product_id") or p.get("item_id") or p.get("id") or ""),
            "title": p.get("title") or p.get("product_title") or "",
            "category": p.get("category_name") or "General",
            "price": float(p.get("sale_price") or p.get("price") or 0.0),
            "currency": p.get("currency") or "USD",
            "image": p.get("image_url") or (p.get("images") or [None])[0] if p.get("images") else p.get("image"),
            "url": p.get("product_url") or p.get("detail_url") or p.get("url") or "",
            "rating": float(p.get("rating") or 0.0),
            "meta": p,
        })
    return out

async def generate_promo_link(url: str) -> str:
    """
    Create/resolve an affiliate deep link for a given product URL.
    If your portal isn't wired yet, just returns the original URL
    or adds a harmless marker to let you distinguish clicks.
    """
    # Try real API call first (adjust path to your portal)
    resp = await _ali_get("/affiliate/promotion/link/generate", {
        "source_url": url,
        # "tracking_id": settings.ALI_TRACKING_ID,  # if your portal requires it
        "redirect_uri": getattr(settings, "ALI_REDIRECT_URI", None),
    })
    promo = (
        resp.get("data", {}).get("promotion_url")
        or resp.get("result", {}).get("promotionUrl")
    )
    if promo:
        return promo

    # Fallback: return original URL (or append a marker param)
    joiner = "&" if "?" in url else "?"
    return f"{url}{joiner}aff_src=ai_mall"
