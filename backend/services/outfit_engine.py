# backend/services/outfit_engine.py
from typing import Dict, List

def assemble_outfit(body_type: str, undertone: str, vibe_map: Dict, budget: int) -> Dict:
    # budget tiers
    tier = "budget" if budget < 80 else ("mid" if budget < 200 else "premium")

    # palette tweak by undertone
    palette = list(vibe_map["palette"])
    if undertone == "cool":
        palette = [p.replace("camel","taupe").replace("beige","ivory") for p in palette]
    elif undertone == "warm":
        palette = [p.replace("chrome silver","gold") for p in palette]

    # simple size/harmony notes
    fit_notes = {
        "petite": "prefer cropped/above-ankle lengths to elongate.",
        "average": "standard lengths; balance top & bottom.",
        "tall/slender": "embrace longlines & stacked layers."
    }[body_type]

    items: List[Dict] = []
    cuts = vibe_map["cuts"]
    for c in cuts:
        items.append({
            "item": c,
            "color_hint": palette[0],
            "price_tier": tier,
            "affiliate_url": "https://example.com/affiliates?sku="+c.replace(" ","-")
        })

    return {
        "budget_tier": tier,
        "palette": palette,
        "fit_notes": fit_notes,
        "items": items
    }
