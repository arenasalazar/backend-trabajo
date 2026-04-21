from fastapi import APIRouter
router = APIRouter()

@router.get("/{validation_id}")
async def get_report(validation_id: int):
    # Generar y devolver reporte
    # ...código...
    return {"report_url": ""}
