import os, uuid, base64, mimetypes, re
from pathlib import Path
import requests

UPLOADS_ROOT = Path("uploads")
TMP_DIR = UPLOADS_ROOT / "tmp"
OUT_DIR = UPLOADS_ROOT / "outputs"
TMP_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)

def _ext_from_content_type(ct: str, fallback=".png"):
    if not ct:
        return fallback
    ext = mimetypes.guess_extension(ct.split(";")[0].strip())
    return ext or fallback

def _save_bytes_to_tmp(data: bytes, ext: str = ".png") -> str:
    fname = f"{uuid.uuid4().hex}{ext}"
    path = TMP_DIR / fname
    with open(path, "wb") as f:
        f.write(data)
    return str(path)

def _download_selfie(url: str) -> str:
    """Accepts http(s), data:image;base64, or existing local path.
       Returns a local file path."""
    if not isinstance(url, str):
        raise ValueError("selfie_url must be a string")

    # data URL
    if url.startswith("data:image"):
        header, b64data = url.split(",", 1)
        m = re.search(r"data:image/([^;]+);base64", header)
        ext = f".{m.group(1)}" if m else ".png"
        return _save_bytes_to_tmp(base64.b64decode(b64data), ext)

    # http(s)
    if url.startswith("http://") or url.startswith("https://"):
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        r.raise_for_status()
        ext = _ext_from_content_type(r.headers.get("Content-Type"), ".png")
        return _save_bytes_to_tmp(r.content, ext)

    # local path
    if os.path.exists(url):
        return url

    raise ValueError(f"Unsupported selfie_url: {url}")

# ---- your real generator below uses _download_selfie() ----
def make_talking_video(selfie_url: str, text: str, voice: str | None = None) -> str:
    """
    Generate a talking-head video from a selfie and text.
    Return the *local file path* to an mp4 saved under uploads/outputs.
    """
    img_path = _download_selfie(selfie_url)

    # TODO: call your real SadTalker pipeline here.
    # For now, write a tiny placeholder mp4 so the route works.
    out_path = OUT_DIR / f"{uuid.uuid4().hex}.mp4"
    with open(out_path, "wb") as f:
        f.write(b"\x00\x00\x00\x18ftypmp42\x00\x00\x00\x00mp42mp41")  # minimal stub header

    return str(out_path)

# Backward-compat for routers calling the old name
def talking_head_with_tts(selfie_url: str, text: str, voice: str | None = None) -> str:
    return make_talking_video(selfie_url, text=text, voice=voice)

