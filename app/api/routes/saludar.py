"""Ruta de ejemplo (POST /saludar): saluda al nombre recibido en el body."""

from fastapi import APIRouter

from app.schemas.saludo import SaludoRequest, SaludoResponse

router = APIRouter()


@router.post("/saludar", response_model=SaludoResponse)
def saludar(body: SaludoRequest) -> SaludoResponse:
    return SaludoResponse(mensaje=f"Hola {body.name}, un saludo")
