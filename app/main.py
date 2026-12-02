"""Punto de entrada: instancia de FastAPI y registro de rutas."""

from fastapi import FastAPI

from app.api.routes import predict, saludar
from app.core.config import APP_TITLE

app = FastAPI(title=APP_TITLE)

app.include_router(saludar.router)
app.include_router(predict.router)
