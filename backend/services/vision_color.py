# backend/services/vision_color.py
from PIL import Image, ImageStat

def _avg_rgb(img: Image.Image):
    if img.mode != "RGB":
        img = img.convert("RGB")
    stat = ImageStat.Stat(img)
    r, g, b = [x / (img.width * img.height) for x in stat.sum]
    return r, g, b

def detect_undertone_and_season(img: Image.Image) -> dict:
    # tiny heuristic: compares channels + warmth
    r, g, b = _avg_rgb(img.resize((128, 128)))
    warmth = r - b
    undertone = "neutral"
    if warmth > 12: undertone = "warm"
    elif warmth < -12: undertone = "cool"

    # “season” by saturation/brightness feel
    brightness = (r + g + b) / 3
    season = "summer" if undertone == "cool" else "autumn"
    if brightness > 180: season = "spring" if undertone == "warm" else "winter"
    return {"undertone": undertone, "season": season}
