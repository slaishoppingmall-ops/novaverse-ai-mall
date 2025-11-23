from fastapi import APIRouter, UploadFile, File
from pathlib import Path; import uuid

router = APIRouter()
UPLOAD_DIR = Path("data/uploads"); UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

@router.post("/upload/selfie")
async def upload(file: UploadFile = File(...)):
    ext = Path(file.filename).suffix
    name = f"{uuid.uuid4()}{ext}"
    path = UPLOAD_DIR / name
    with open(path, "wb") as f: f.write(await file.read())
    # return a tokenized path (mock "signed" URL)
    return {"key": name, "url": f"/static/{name}?t={uuid.uuid4().hex}"}