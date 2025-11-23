# backend/main.py
"""
NovaVerse AI — Unified FastAPI backend
Author: Sabrina Layadi
"""

import os
import sys
from typing import Optional
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse

# ----------------------------
# Path setup
# ----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# Single place to change your public API prefix
API_PREFIX = os.getenv("NOVA_API_PREFIX", "/api")

# ----------------------------
# FastAPI app
# ----------------------------
app = FastAPI(
    title="NovaVerse AI Mall",
    description="AI-curated lifestyle mall backend — Cloth, Beauty, Food, Travel",
    version="1.0.0",
    contact={"name": "NovaVerse", "url": "https://novaverse.ai"},
)

# ----------------------------
# CORS
# ----------------------------
allowed_origins = os.getenv("NOVA_CORS_ORIGINS", "*")
origins = [o.strip() for o in allowed_origins.split(",")] if allowed_origins else ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------
# Static files (images, exports)
# ----------------------------
static_dir = os.path.join(BASE_DIR, "static")
os.makedirs(static_dir, exist_ok=True)
app.mount("/static", StaticFiles(directory=static_dir), name="static")

# ----------------------------
# Helper: safe import of routers
# ----------------------------
def safe_router(module_path: str, attr: str = "router"):
    try:
        mod = __import__(module_path, fromlist=[attr])
        r = getattr(mod, attr)
        return r
    except Exception:
        return None

# ----------------------------
# Include routers (all under /api)
# NOTE: If a router already has its own prefix, FastAPI will nest it under /api.
# ----------------------------
core_router_paths = [
    "routers.food",
    "routers.travel",
    "routers.affiliate",      # should expose /affiliate/resolve etc.
]

optional_router_paths = [
    "routers.cloth_plaza",
    "routers.cloth",
    "routers.beauty_plaza",
    "routers.beauty",
    "routers.products",
    "routers.style_router",
    "routers.tryon_router",
    "routers.upload",
    "routers.glamhead",
    "routers.mirror",
    "routers.mock_router",
    "routers.plazas",         # if you keep a combined plaza router
]

for path in core_router_paths + optional_router_paths:
    r = safe_router(path)
    if r:
        app.include_router(r, prefix=API_PREFIX)

# ----------------------------
# System routes
# ----------------------------
@app.get("/", include_in_schema=False)
def root():
    # Redirect root to docs for convenience
    return RedirectResponse(url="/docs")

@app.get(f"{API_PREFIX}/ping", tags=["system"])
def ping():
    return {"pong": True}

@app.get(f"{API_PREFIX}/health", tags=["system"])
def health():
    return {
        "status": "ok",
        "app": "NovaVerse AI",
        "routes": len(app.routes),
        "prefix": API_PREFIX,
    }

# ----------------------------
# Startup log
# ----------------------------
@app.on_event("startup")
async def on_startup():
    print("🚀 NovaVerse AI Mall backend booted")
    print(f"📁 BASE_DIR     : {BASE_DIR}")
    print(f"🌐 API_PREFIX   : {API_PREFIX}")
    print(f"🔓 CORS origins : {origins}")
    print(f"📦 Route count  : {len(app.routes)}")

# ----------------------------
# Dev server entry
# ----------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", "8000")),
        reload=True,
    )
