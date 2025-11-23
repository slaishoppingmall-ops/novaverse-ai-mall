# services/style_engine.py
# temporary mock until your outfit generator is ready

def generate_outfit(input_data):
    # returns 3 dummy items so /style/outfit works
    return {
        "items": [
            {
                "title": "Mock Blazer • Beige",
                "image": "https://source.unsplash.com/600x400/?beige,blazer",
                "priceCHF": 99,
                "via": "Fallback"
            },
            {
                "title": "Mock Pants • White",
                "image": "https://source.unsplash.com/600x400/?white,trousers",
                "priceCHF": 89,
                "via": "Fallback"
            },
            {
                "title": "Mock Sneakers • Neutral",
                "image": "https://source.unsplash.com/600x400/?white,sneakers",
                "priceCHF": 69,
                "via": "Fallback"
            }
        ],
        "explanation": "Using neutral palette (mock style engine)",
        "usedInput": input_data
    }
