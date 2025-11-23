from pydantic import BaseModel
from typing import Optional, List, Dict


class RawProduct(BaseModel):
source: str # 'aliexpress', 'awin', 'csv'
raw: Dict


class ProductNorm(BaseModel):
id: str # stable (source + sku)
sku: str
source: str # 'aliexpress' | 'awin' | 'csv'
brand: Optional[str]
title: str
category: str # top|bottom|shoes|accessory|beauty|hotel|flight|meal
subcategories: List[str] = []
price: float
currency: str
images: List[str]
product_url: str # merchant URL (non‑aff)
affiliate_program: Optional[str] = None # 'aliexpress', 'awin', ...
affiliate_tracking: Optional[Dict] = None
color_tags: List[str] = []
undertone_tags: List[str] = []
body_compat: List[str] = []
vibes: List[str] = []


# adapters


def from_aliexpress(item: Dict) -> ProductNorm: ...


def from_awin(item: Dict) -> ProductNorm: ...


def from_csv(row: Dict) -> ProductNorm: ...