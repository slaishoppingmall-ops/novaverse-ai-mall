import csv, sys
from sqlmodel import Session
from db import engine
from models import Product

PLACEHOLDER_IMG = "https://via.placeholder.com/800x1000?text=AliExpress"

def run(path: str):
    count = 0
    with Session(engine) as s, open(path, "r", encoding="utf-8", errors="ignore", newline="") as f:
        rdr = csv.DictReader(f)
        for row in rdr:
            url = row.get("Product Link") or row.get("product_link") or row.get("url")
            if not url:
                continue
            pid = f"ali_{abs(hash(url))}"
            p = Product(
                id=pid,
                title="AliExpress item",
                image=PLACEHOLDER_IMG,
                price=0.0,
                currency="CHF",
                brand="AliExpress",
                category="Clothing",
                offer_url=url,
            )
            s.merge(p)
            count += 1
            if count % 200 == 0:
                s.commit()
        s.commit()
    print(f"Imported {count} placeholder products from {path}")

if __name__ == "__main__":
    run(sys.argv[1])
