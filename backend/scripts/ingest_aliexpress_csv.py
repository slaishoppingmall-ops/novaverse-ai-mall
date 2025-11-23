import csv, json, os, re, time, hashlib
from pathlib import Path

IN_PATH  = Path("backend/data/import/aliexpress_links.csv")
OUT_PATH = Path("backend/data/products.jsonl")

def parse_ali_id(url: str) -> str:
    # Typical: https://www.aliexpress.com/item/1005006427782204.html?...  -> 1005006427782204
    m = re.search(r"/item/(\d+)\.html", url)
    return m.group(1) if m else hashlib.md5(url.encode()).hexdigest()[:12]

def normalize_row(row):
    original = (row.get("Original URL") or row.get("Product Link") or "").strip()
    tracking = (row.get("Tracking URL") or row.get("Affiliate Link") or "").strip()
    tid      = (row.get("Tracking ID") or "default").strip()
    error    = (row.get("Error Notes") or "").strip()
    return original, tracking, tid, error

def main():
    if not IN_PATH.exists():
        raise SystemExit(f"CSV not found: {IN_PATH}")

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    seen = set()
    added = 0

    with open(IN_PATH, newline="", encoding="utf-8") as f, open(OUT_PATH, "w", encoding="utf-8") as out:
        reader = csv.DictReader(f)
        for row in reader:
            original, tracking, tid, error = normalize_row(row)

            # Skip error rows / non-affiliate
            if not tracking.startswith("https://s.click.aliexpress.com/"):
                continue
            ali_id = parse_ali_id(original)
            if ali_id in seen:
                continue
            seen.add(ali_id)

            # Minimal placeholder product (safe, no scraping):
            product = {
                "id": f"ali_{ali_id}",
                "title": f"AliExpress Item {ali_id}",
                "brand": "AliExpress",
                "category": "Clothing",   # adjust if you import by category
                "image": "https://placehold.co/800x800?text=AliExpress",
                "price": None,
                "currency": "CHF",
                "redirectPath": f"/r/ali_{ali_id}",  # your app can resolve this to 'tracking'
                "offerUrl": tracking,
                "sourceUrl": original,
                "retailer": "ALIEXPRESS",
                "tags": ["aliexpress"],
                "created_at": int(time.time()),
            }
            out.write(json.dumps(product, ensure_ascii=False) + "\n")
            added += 1

    print(f"✅ Wrote {added} products to {OUT_PATH}")

if _name_ == "_main_":
    main()