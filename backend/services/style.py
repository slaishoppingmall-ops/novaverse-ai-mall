# services/style.py
import random

def generate_outfit(vibe: str, undertone: str):
    base = {
        "y2k": ["mini skirt", "crop top", "platform boots"],
        "grunge": ["oversized hoodie", "ripped jeans", "combat boots"],
        "streetwear": ["cargo pants", "graphic tee", "sneakers"],
        "luxury": ["silk blouse", "tailored pants", "heels"],
    }

    palette = {
        "cool": ["silver", "blue", "grey"],
        "warm": ["gold", "beige", "brown"],
        "neutral": ["white", "black", "cream"],
    }

    vibe_items = base.get(vibe.lower(), base["streetwear"])
    colors = palette.get(undertone.lower(), palette["neutral"])
    chosen_color = random.choice(colors)

    return {
        "vibe": vibe,
        "top": f"{chosen_color} {vibe_items[1]}",
        "bottom": f"{chosen_color} {vibe_items[0]}",
        "shoes": f"{chosen_color} {vibe_items[2]}"
    }


