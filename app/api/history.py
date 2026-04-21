from fastapi import APIRouter
router = APIRouter()

@router.get("/")
async def get_history():
    # Consultar historial de validaciones
    # ...código...
    return {"history": []}
