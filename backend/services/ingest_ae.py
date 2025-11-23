import os, time, requests
from typing import List, Dict

AE_BASE = os.getenv("AE_BASE_URL","https://api-sg.aliexpress.com/sync")
AE_TOKEN = os.getenv("AE_ACCESS_TOKEN")  # set after OAuth

# Fashion keyword buckets (keeps kitchen out)
KEYWORDS = ["dress","hoodie","jeans","skirt","top","blouse","t shirt","t-shirt",
            "jacket","coat","sweater","cardigan","pants","trousers","shorts",
            "leggings","sneakers","heels","boots","bag","belt","hat","scarf",
            "earrings","necklace","bracelet","ring","socks"]

BLOCK = ["kitchen","lamp","sofa","garden","charger","cable","plug","vacuum","mop","pan","toy"]

def _post(path, data):
    url=f"{AE_BASE}{path}"
    r=requests.post(url, data=data, timeout=30)
    r.raise_for_status()
    try: return r.json()
    except: return {"raw": r.text}

def _looks_fashion(title:str)->bool:
    t=(title or "").lower()
    if any(b in t for b in BLOCK): return False
    return any(k in t for k in KEYWORDS)

def search_products(q:str, page_no:int=1, page_size:int=40)->List[Dict]:
    """
    Use Affiliate search (simplified). Replace `method`/path with what your account exposes.
    """
    payload = {
        "access_token": AE_TOKEN,
        "method": "aliexpress.affiliate.product.query",
        "keywords": q,
        "page_no": page_no,
        "page_size": page_size,
        "sort": "SALE_PRICE_ASC",
    }
    res = _post("/api.getPromotionLinks/", payload)  # some accounts use different paths; keep your working one
    # Normalize from your actual response shape:
    items = res.get("resp_result",{}).get("result",{}).get("products",[]) or \
            res.get("result",{}).get("products",[]) or []
    out=[]
    for p in items:
        title = p.get("product_title") or p.get("title")
        if not _looks_fashion(title): continue
        out.append({
            "id": str(p.get("product_id") or p.get("id")),
            "title": title,
            "brand": p.get("shop_name") or "Ali",
            "image": (p.get("product_main_image_url") or p.get("image_url")),
            "price": float(p.get("target_sale_price") or p.get("sale_price") or 0),
            "currency": (p.get("target_sale_price_currency") or p.get("currency") or "USD"),
            "category": "guess",
            "affiliate_url": p.get("promotion_link") or p.get("target_url") or p.get("product_detail_url"),
            "colors": [],
            "vibes": [],
            "undertones": [],
            "body_shapes": [],
        })
    return out

def seed_from_keywords(keywords=KEYWORDS[:8], pages=1)->List[Dict]:
    stash=[]
    for kw in keywords:
        for pg in range(1, pages+1):
            try: stash += search_products(kw, page_no=pg)
            except Exception as e: print("INGEST ERR", kw, e)
            time.sleep(0.5)
    # naive category guess by keyword:
    for it in stash:
        t=it["title"].lower()
        it["category"] = ("shoes" if any(w in t for w in ["sneaker","boot","heel"])
                          else "accessory" if any(w in t for w in ["earring","ring","necklace","bracelet","belt","hat","bag","scarf"])
                          else "bottom" if any(w in t for w in ["jeans","skirt","pants","trousers","shorts","leggings"])
                          else "top")
    return stash
