# backend/services/makeup_rules.py
from typing import Dict, Any

PALETTES = {
    "cool": {
        "foundation": "neutral-rosy",
        "blush": ["rose pink", "cool mauve"],
        "lipstick": ["dusty rose", "berry"],
        "eyeshadow": ["taupe", "plum shimmer", "cool brown"],
        "highlighter": "icy pearl",
    },
    "warm": {
        "foundation": "golden",
        "blush": ["peach", "apricot"],
        "lipstick": ["warm nude", "coral"],
        "eyeshadow": ["warm brown", "bronze", "gold shimmer"],
        "highlighter": "champagne",
    },
    "neutral": {
        "foundation": "neutral",
        "blush": ["petal pink", "peach rose"],
        "lipstick": ["soft pink", "neutral nude"],
        "eyeshadow": ["soft brown", "rose gold", "topaz"],
        "highlighter": "soft champagne",
    },
    "olive": {
        "foundation": "olive-neutral",
        "blush": ["terracotta", "warm rose"],
        "lipstick": ["spiced nude", "brick rose"],
        "eyeshadow": ["khaki gold", "warm taupe", "bronze"],
        "highlighter": "golden olive",
    },
}

STYLES = {
    "Clean Girl": {
        "eyes": "one-wash neutral shadow, tightline, clear brow gel",
        "skin": "sheer base, cream contour, soft highlight",
        "lips": "tinted balm or gloss",
    },
    "Soft Glam": {
        "eyes": "taupe/rose shimmers, soft wing, wispy lashes",
        "skin": "medium coverage, baked under-eye, glow highlight",
        "lips": "rose or nude satin",
    },
    "Night Out": {
        "eyes": "smoky outer V, metallic lid, fuller lashes",
        "skin": "full coverage, sculpted contour",
        "lips": "nude gloss or deep berry (pick one focal point)",
    },
    "Y2K Pop": {
        "eyes": "frosty shimmer, inner-corner pop",
        "skin": "soft matte base, subtle highlight",
        "lips": "juicy gloss, overline",
    },
}

def recommend_makeup(skin_tone: str, undertone: str, style_hint: str | None = None) -> Dict[str, Any]:
    u = undertone.lower()
    if u not in PALETTES:
        u = "neutral"
    palette = PALETTES[u]
    style = STYLES.get(style_hint or "Soft Glam")
    shades = {
        "foundation": f"{palette['foundation']} ({skin_tone})",
        "blush": palette["blush"][0],
        "lipstick": palette["lipstick"][0],
        "eyeshadow": ", ".join(palette["eyeshadow"][:2]),
        "highlighter": palette["highlighter"],
    }
    steps = [
        "Moisturize + prime.",
        f"Apply {shades['foundation']} base; set T-zone lightly.",
        "Cream contour under cheekbones, jaw, and temples (light).",
        f"Blush: {shades['blush']} on apples and sweep to temples.",
        f"Eyes: {shades['eyeshadow']} on lid, deeper shade on outer corner.",
        "Tightline; mascara or light wispy lashes.",
        f"Highlighter: {shades['highlighter']} on cheekbones, nose bridge.",
        f"Lips: {shades['lipstick']} (line softly, then fill).",
    ]
    return {
        "style": style_hint or "Soft Glam",
        "shades": shades,
        "application": steps,
        "pro_tips": [
            "Match foundation to neck (not just face).",
            "If eyes are bold, keep lips softer (and vice versa).",
        ],
        "style_notes": style,
    }
