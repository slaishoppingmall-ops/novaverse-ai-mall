import csv, json, sys
from pathlib import Path
from urllib.parse import quote
from sqlmodel import Session
from db import engine
from models import Product
from affiliates import make_affiliate_url

def rows_from(path: Path):
if path.suffix.lower() == ".csv":
with path.open("r", encoding="utf-8") as f:
yield from csv.DictReader(f)
elif path.suffix.lower() in (".jsonl",".ndjson"):
with path.open("r", encoding="utf-8") as f:
for line in f:
yield json.loads(line)
else:
raise SystemExit("Use .csv or .jsonl")

def run(path: str, source: str):
p = Path(path)
count = 0
with Session(engine) as s:
for r in rows_from(p):
try:
pid = str(r.get("id") or r["sku"])
title = r["title"].strip()
image = r.get("image") or r.get("image_url")
url = r.get("url") or r.get("product_url")
price = float(r["price"])
currency = (r.get("currency") or "USD").upper()
brand = r.get("brand") or source.title()
category = r.get("category") or "Clothing"

aff = make_affiliate_url(source, quote(url, safe=":/?&=%"))
prod = Product(
id=pid, title=title, image=image, price=price, currency=currency,
brand=brand, category=category, offer_url=aff
)
s.merge(prod) # upsert
count += 1
if count % 200 == 0:
s.commit()
except Exception as e:
print("skip row:", e)
s.commit()
print(f"Imported {count} items from {source}")

if __name__ == "__main__":
# examples:
# python scripts/import_feed.py data/aliexpress.csv ALIEXPRESS
# python scripts/import_feed.py data/shein.jsonl SHEIN
run(sys.argv[1], sys.argv[2])

