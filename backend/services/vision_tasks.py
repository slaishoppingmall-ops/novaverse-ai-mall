from hashlib import md5
from services.cache import key, get_json, set_json

def deterministic_undertone(image_url: str):
    k = key("undertone", image_url)
    if (cached := get_json(k)):
        return cached
    h = int(md5(image_url.encode()).hexdigest(), 16)
    result = {
        "undertone": ["cool", "warm", "neutral"][h % 3],
        "skin_tone": ["fair", "light", "medium", "tan", "deep"][h % 5],
    }
    set_json(k, result)
    return result


def deterministic_landmarks(image_url: str):
    k = key("landmarks", image_url)
    if (cached := get_json(k)):
        return cached
    h = int(md5(image_url.encode()).hexdigest(), 16)
    pts = []
    base = h % 97
    for i in range(8):
        x = (base * (i + 3) * 37) % 200 + 28
        y = (base * (i + 5) * 53) % 200 + 28
        pts.append({"x": int(x), "y": int(y)})
    result = {"points": pts, "box": {"x": 16, "y": 16, "w": 224, "h": 224}}
    set_json(k, result)
    return result


