# backend/store.py
from typing import Dict, Optional, List
from pydantic import BaseModel
from datetime import datetime

class Product(BaseModel):
    id: str
    title: str
    image: str
    price: float
    currency: str = "CHF"
    rating: Optional[float] = None
    reviewsCount: Optional[int] = None
    category: Optional[str] = None
    brand: Optional[str] = None
    offerUrl: Optional[str] = None
    redirectPath: Optional[str] = None

class Offer(BaseModel):
    id: str
    affiliate_url: str
    product_id: str
    clicks: int = 0
    created_at: datetime = datetime.utcnow()

PRODUCTS: Dict[str, Product] = {}
OFFERS: Dict[str, Offer] = {}
