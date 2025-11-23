import csv, json, sys
from sqlalchemy.orm import Session
from ..db import SessionLocal
from ..models import Product

def upsert(p:dict, db:Session):
    row = Product(id=p.get("id")) if p.get("id") else Product()
    row.title=p["title"]; row.brand=p.get("brand",""); row.category=p["category"]
    row.color=p.get("color","neutral"); row.price=float(p["price"])
    row.currency=p.get("currency","USD"); row.affiliate_url=p["affiliate_url"]
    db.add(row)

def main(path:str):
    db=SessionLocal()
    items=[]
    if path.endswith(".csv"):
        with open(path, newline="", encoding="utf-8") as f:
            items=list(csv.DictReader(f))
    else:
        items=json.load(open(path, encoding="utf-8"))
    for p in items: upsert(p, db)
    db.commit(); print(f"Imported {len(items)} products")

if _name=="main_":
    main(sys.argv[1])