import os, time, base64
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/snapshots", tags=["Snapshots"])
SNAP_DIR = "uploads/snapshots"
os.makedirs(SNAP_DIR, exist_ok=True)

class SnapshotIn(BaseModel):
    data_url: str
    name: str | None = None

@router.post("/")
def save_snapshot(payload: SnapshotIn):
    header, b64 = payload.data_url.split(",", 1)
    raw = base64.b64decode(b64)
    name = payload.name or f"overlay_{int(time.time())}.png"
    path = os.path.join(SNAP_DIR, name)
    with open(path, "wb") as f:
        f.write(raw)
    return {"ok": True, "url": f"/uploads/snapshots/{name}"}

@router.get("/")
def list_snapshots():
    files = [f"/uploads/snapshots/{f}" for f in sorted(os.listdir(SNAP_DIR), reverse=True) if f.endswith(".png")]
    return {"snapshots": files}
