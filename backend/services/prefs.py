# backend/services/prefs.py
import os, json
STORE = os.path.join(os.path.dirname(__file__), "..", "data", "user_prefs.json")

def load():
    if not os.path.exists(STORE): return {}
    return json.load(open(STORE,"r",encoding="utf-8"))

def save(data): json.dump(data, open(STORE,"w",encoding="utf-8"), ensure_ascii=False, indent=2)

def like(user_id, product):
    db = load()
    u = db.setdefault(user_id, {"brands":{}, "colors":{}, "ids":{}})
    brand = product.get("brand")
    for c in product.get("colors",[]): u["colors"][c]=u["colors"].get(c,0)+1
    if brand: u["brands"][brand]=u["brands"].get(brand,0)+1
    u["ids"][product["id"]] = 1
    save(db); return u
