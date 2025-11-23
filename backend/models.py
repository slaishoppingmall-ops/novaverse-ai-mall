# backend/models.py
from typing import List, Dict, Optional
from pydantic import BaseModel

from sqlmodel import SQLModel, Field
from sqlalchemy import Column, UniqueConstraint
from sqlalchemy.dialects.sqlite import JSON as SAJSON  # works for SQLite; for Postgres use sqlalchemy.JSON

# ── ORM table: Product ──
class Product(SQLModel, table=True):
    __tablename__ = "products"
    __table_args__ = (UniqueConstraint("source", "sku", name="uq_source_sku"),)

    id: Optional[int] = Field(default=None, primary_key=True)
    source: str = Field(index=True, max_length=32)        # "aliexpress" | "shein"
    sku: str = Field(index=True, max_length=128)
    title: str = Field(max_length=512)
    category: Optional[str] = Field(default="General", max_length=128)
    price: float = 0.0
    currency: str = Field(default="USD", max_length=8)
    image: Optional[str] = None
    url: str
    deep_link: Optional[str] = None
    rating: float = 0.0
    # store meta as JSON
    meta: Dict = Field(sa_column=Column(SAJSON))

# ── existing Pydantic schemas (unchanged) ──
class Point(BaseModel):
    x: int
    y: int

class Box(BaseModel):
    x: int
    y: int
    w: int
    h: int

class LandmarksOut(BaseModel):
    points: List[Point]
    box: Box

class SignUploadIn(BaseModel):
    filename: str
    content_type: str = "image/jpeg"

class SignedUrl(BaseModel):
    url: str
    method: str
    headers: Dict[str, str] = {}
    fields: Dict[str, str] = {}  # only used for S3 POST

class SignUploadOut(BaseModel):
    upload: SignedUrl
    public_url: str

