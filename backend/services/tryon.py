# backend/services/tryon.py
import base64
import io
import os
from PIL import Image

def _decode_data_url_png(data_url: str) -> Image.Image:
    """
    Accepts data:image/png;base64,... and returns a PIL Image (RGBA).
    """
    if not data_url.startswith("data:image"):
        raise ValueError("Expected data URL (data:image/png;base64,...)")
    b64 = data_url.split(",", 1)[1]
    raw = base64.b64decode(b64)
    return Image.open(io.BytesIO(raw)).convert("RGBA")

def _find_mannequin_path() -> str:
    """
    Find mannequin.png relative to backend/static or services/../static.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, "..", "static", "mannequin.png"),         # backend/static
        os.path.join(here, "..", "..", "static", "mannequin.png"),    # project/static if layout differs
        os.path.join(here, "mannequin.png"),                          # fallback
    ]
    for p in candidates:
        p = os.path.normpath(p)
        if os.path.exists(p):
            return p
    raise FileNotFoundError("mannequin.png not found in static paths")

def simple_overlay(face_b64: str) -> bytes:
    """
    Places the uploaded face (data URL) onto a mannequin template.
    Returns PNG bytes.
    """
    face = _decode_data_url_png(face_b64)
    base_path = _find_mannequin_path()
    base = Image.open(base_path).convert("RGBA")

    # naive placement: face width = 1/4 base width, centered, near top
    w = base.width // 4
    new_h = int(w * face.height / face.width)
    face = face.resize((w, new_h), Image.LANCZOS)

    x = base.width // 2 - w // 2
    y = int(base.height * 0.12)

    out = base.copy()
    out.alpha_composite(face, (x, y))

    buf = io.BytesIO()
    out.save(buf, format="PNG")
    return buf.getvalue()

