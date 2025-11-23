# backend/services/aliexpress_client.py
import hashlib, hmac, time, httpx
from typing import Dict, Any, List
from backend.config import settings
from backend.schemas import ProductIn
