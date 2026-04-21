from pydantic import BaseModel
from typing import Optional

class FileUploadResponse(BaseModel):
    file_id: int

class ValidationResponse(BaseModel):
    validation_id: int
    status: str

class HistoryItem(BaseModel):
    id: int
    created_at: str
    status: str

class ReportResponse(BaseModel):
    report_url: str
