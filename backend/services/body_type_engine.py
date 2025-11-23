# backend/services/body_type_engine.py
from typing import Dict
from PIL import Image
import io, requests

UA = {"User-Agent":"NovaVerse/1.0 (+local)"}

def download_image(url: str) -> Image.Image:
    if url.startswith("file://"):
        p = url.replace("file://","")
        return Image.open(p)
    r = requests.get(url, timeout=20, headers=UA)
    r.raise_for_status()
    return Image.open(io.BytesIO(r.content))

def estimate_body_type(img: Image.Image) -> str:
    w, h = img.size
    ratio = h / max(1, w)
    if ratio < 1.25: return "petite"
    if ratio < 1.7:  return "average"
    return "tall/slender"

def vibe_to_style(vibe: str) -> Dict:
    vibe = (vibe or "clean girl").lower().strip()
    table = {
        "y2k": {
            "cuts": ["low-rise jeans","mini skirt","baby tee"],
            "palette": ["pastel pink","baby blue","chrome silver"]
        },
        "emo": {
            "cuts": ["band tee","skinny jeans","zip hoodie"],
            "palette": ["black","charcoal","crimson"]
        },
        "grunge": {
            "cuts": ["oversized flannel","pleather pants","combat boots"],
            "palette": ["olive","oxblood","ash"]
        },
        "streetwear": {
            "cuts": ["boxy hoodie","cargo pants","chunky sneakers"],
            "palette": ["black","white","neon green"]
        },
        "clean girl": {
            "cuts": ["tailored blazer","satin slip","white sneaker"],
            "palette": ["beige","cream","camel"]
        }
    }
    return table.get(vibe, table["clean girl"])
