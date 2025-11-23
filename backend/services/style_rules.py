import json, os
from services.fx import to_currency

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "seed_products.json")
DATA = json.load(open(DATA_PATH,"r",encoding="utf-8")) if os.path.exists(DATA_PATH) else []
SLOTS = ["top","bottom","shoes","accessory"]

def score(p, vibe, undertone, body):
    s = 0
    if p["category"] in SLOTS: s += 3
    if vibe in (p.get("vibes") or []): s += 2
    if undertone in (p.get("undertones") or []): s += 2
    if body in (p.get("body_shapes") or []): s += 1
    return s

def pick_best(vibe, undertone, body):
    chosen = {}
    used=set()
    for slot in SLOTS:
        cand=[x for x in DATA if x.get("category")==slot and x.get("id") not in used]
        if not cand: continue
        best=max(cand, key=lambda x: (score(x,vibe,undertone,body), -x["price"]))
        chosen[slot]=best; used.add(best["id"])
    return chosen

def to_total(items, dst="CHF"):
    total = 0.0
    for v in items.values():
        total += to_currency(v["price"], v["currency"], dst)
    return round(total,2), dst

def generate_sets(vibe, undertone, body, k=3):
    out=[]
    for _ in range(k):
        items=pick_best(vibe,undertone,body)
        total, cur = to_total(items, "CHF")
        out.append({"items": items, "total": total, "currency": cur,
                    "vibe": vibe, "undertone": undertone, "body_shape": body})
    return out
