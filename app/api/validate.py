from fastapi import APIRouter
router = APIRouter()

@router.post("/")
async def start_validation(excel_file_id: int, pdf_file_id: int):
    # Ejecutar validación
    # ...código...
    return {"validation_id": 1, "status": "completed"}
