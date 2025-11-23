from fastapi import APIRouter

router = APIRouter()

@router.get("/hello")
async def test_plaza():
    return {"message": "Plazas route is working ✅"}
