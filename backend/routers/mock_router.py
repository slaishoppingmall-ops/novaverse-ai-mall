from fastapi import APIRouter
from pydantic import BaseModel
from PIL import Image
from io import BytesIO
import base64, requests, os, uuid
from pathlib import Path

router = APIRouter(prefix="/mock", tags=["Mock"])

UPLOADS_ROOT = Path("uploads")
OUT_DIR = UPLOADS_ROOT / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

class OutfitIn(BaseModel):
    selfie_url: str

def _load_image(url: str) -> Image.Image:
    if url.startswith("data:image"):
        header, b64data = url.split(",", 1)
        return Image.open(BytesIO(base64.b64decode(b64data))).convert("RGBA")
    if url.startswith("http://") or url.startswith("https://"):
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        r.raise_for_status()
        return Image.open(BytesIO(r.content)).convert("RGBA")
    if os.path.exists(url):
        return Image.open(url).convert("RGBA")
    raise ValueError(f"Unsupported image source: {url}")

@router.post("/outfit")
def mock_outfit(input: OutfitIn):
    base = _load_image(input.selfie_url)

    # simple overlay / placeholder processing
    canvas = Image.new("RGBA", base.size, (0, 0, 0, 0))
    canvas.alpha_composite(base)

    out_path = OUT_DIR / f"mock_outfit_{uuid.uuid4().hex}.png"
    canvas.save(out_path)
    image_url = "/" + str(out_path).replace("\\", "/")
    return {
        "ok": True,
        "image_url": image_url,
        "note": "mock preview saved"
    }

