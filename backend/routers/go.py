from fastapi import APIRouter, HTTPException
from fastapi.responses import RedirectResponse

router = APIRouter(tags=["Go"])
GO_MAP = {}

@router.get("/go/{slug}")
def go(slug: str):
    url = GO_MAP.get(slug)
    if not url:
        raise HTTPException(404, "Unknown slug")
    return RedirectResponse(url, status_code=302)
