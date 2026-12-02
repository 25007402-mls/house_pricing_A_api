"""Esquemas Pydantic del ejemplo POST /saludar."""

from pydantic import BaseModel


class SaludoRequest(BaseModel):
    """Body de entrada: {"name": "..."}."""

    name: str


class SaludoResponse(BaseModel):
    """Respuesta: {"mensaje": "Hola <name>, un saludo"}."""

    mensaje: str
