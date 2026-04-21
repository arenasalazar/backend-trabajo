from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import upload, validate, history, report

app = FastAPI(title="Validador de Guía de Precios")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload.router, prefix="/upload")
app.include_router(validate.router, prefix="/validate")
app.include_router(history.router, prefix="/history")
app.include_router(report.router, prefix="/report")
