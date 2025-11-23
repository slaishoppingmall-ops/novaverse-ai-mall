# backend/services/beauty_engine_adv.py
from typing import Dict
from PIL import Image, ImageStat
import io, requests, asyncio, os
import edge_tts

UA = {"User-Agent":"NovaVerse/1.0 (+local)"}

def download_image(url: str) -> Image.Image:
    if url.startswith("file://"):
        p = url.replace("file://","")
        return Image.open(p)
    r = requests.get(url, timeout=20, headers=UA)
    r.raise_for_status()
    return Image.open(io.BytesIO(r.content))

def detect_skin_type(img: Image.Image) -> str:
    # toy heuristic via brightness variance
    small = img.convert("L").resize((96,96))
    stat = ImageStat.Stat(small)
    var = stat.var[0]
    # more variance ≈ more texture → guess combination/oily
    if var < 500: return "dry"
    if var < 1200: return "normal"
    if var < 2200: return "combination"
    return "oily"

def detect_undertone(img: Image.Image) -> Dict:
    from services.vision_color import detect_undertone_and_season
    return detect_undertone_and_season(img)

def estimate_face_features(img: Image.Image) -> Dict:
    w, h = img.size
    aspect = h / max(1,w)
    return {
        "eye_size": "big" if aspect < 1.3 else "regular",
        "lip_fullness": "medium",
        "cheekbone_height": "high" if aspect > 1.55 else "low",
        "jawline": "soft" if aspect > 1.6 else "defined"
    }

def makeup_recs(undertone: str, season: str, features: Dict, skin_type: str) -> Dict:
    shade_map = {
        "cool":  {"base":"neutral-cool 2","blush":"rose","shadow":"taupe","lip":"berry"},
        "warm":  {"base":"neutral-warm 2","blush":"peach","shadow":"bronze","lip":"coral"},
        "neutral":{"base":"neutral 2","blush":"pink-peach","shadow":"soft brown","lip":"rose nude"},
    }
    shades = shade_map.get(undertone, shade_map["neutral"]).copy()

    tips = []
    if features["cheekbone_height"] == "low":
        tips.append("Contour under cheekbones and highlight tops to lift.")
    else:
        tips.append("Light contour; focus on blush high toward temples.")
    if skin_type == "oily":
        tips.append("Use matte primer and set T-zone with powder.")
    if skin_type == "dry":
        tips.append("Use hydrating primer and cream blush/highlighter.")

    styles = {
        "clean girl": ["soap brows","soft matte base","glossy lip"],
        "glam": ["defined wing","soft cut crease","matte lip"],
        "k-beauty": ["gradient lip","airy blush","dewy base"]
    }

    return {
        "shades": shades,
        "styles": styles,
        "application": tips
    }

# --- Instructor voice (Edge TTS) ---
async def _edge_tts_async(text: str, out_mp3: str, voice: str):
    os.makedirs(os.path.dirname(out_mp3), exist_ok=True)
    communicate = edge_tts.Communicate(text, voice=voice, rate="+5%")
    await communicate.save(out_mp3)

def synth_instructor_audio(text: str, out_mp3: str, voice: str = "en-US-JennyNeural") -> str:
    asyncio.run(_edge_tts_async(text, out_mp3, voice))
    return out_mp3
