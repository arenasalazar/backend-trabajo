
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from app.models.db import get_connection
import os
from datetime import datetime
from pathlib import Path

UPLOAD_DIR = Path(__file__).parent.parent.parent / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

router = APIRouter()

def save_file_to_disk(file: UploadFile, filetype: str) -> str:
    ext = os.path.splitext(file.filename)[1]
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    filename = f"{filetype}_{timestamp}{ext}"
    filepath = UPLOAD_DIR / filename
    with open(filepath, "wb") as f:
        f.write(file.file.read())
    return str(filepath)

def register_file_in_db(filename: str, filetype: str, path: str) -> int:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO files (filename, filetype, upload_time, path) VALUES (?, ?, ?, ?)",
        (filename, filetype, datetime.now().isoformat(), path)
    )
    file_id = cur.lastrowid
    conn.commit()
    conn.close()
    return file_id

@router.post("/excel")
async def upload_excel(file: UploadFile = File(...)):
    if not file.filename.endswith((".xlsx", ".xls")):
        raise HTTPException(status_code=400, detail="El archivo debe ser Excel (.xlsx o .xls)")
    path = save_file_to_disk(file, "excel")
    file_id = register_file_in_db(file.filename, "excel", path)
    return JSONResponse({"file_id": file_id, "filename": file.filename})

@router.post("/pdf")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="El archivo debe ser PDF")
    path = save_file_to_disk(file, "pdf")
    file_id = register_file_in_db(file.filename, "pdf", path)
    return JSONResponse({"file_id": file_id, "filename": file.filename})
