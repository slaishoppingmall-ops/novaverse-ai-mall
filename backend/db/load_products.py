# backend/db/load_products.py
from datetime import datetime
from store import PRODUCTS, OFFERS, Product, Offer

def seed_demo():
    if "demo-1" in PRODUCTS:
        return
    pid = "demo-1"
    PRODUCTS[pid] = Product(
        id=pid,
        title="Y2K Glitter Crop Tee",
        image="https://images.unsplash.com/photo-1515378791036-0648a3ef77b2?w=800&q=80",
        price=19.99,
        currency="CHF",
        rating=4.6,
        reviewsCount=132,
        category="Clothing",
        brand="AI Shopping Mall",
        redirectPath="/r/demo-offer-1",
    )
    OFFERS["demo-offer-1"] = Offer(
        id="demo-offer-1",
        affiliate_url="https://s.click.aliexpress.com/e/_c3I7d19d",
        product_id=pid,
        clicks=0,
        created_at=datetime.utcnow(),
    )
