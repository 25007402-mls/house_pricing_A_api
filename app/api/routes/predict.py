"""Predicción de SalePrice: una vivienda (POST /predict_one_row) o varias
(POST /predict_multiple_rows)."""

from datetime import datetime
from typing import Annotated
from uuid import uuid4

from fastapi import APIRouter, Body

from app.core.config import TIMEZONE
from app.schemas.prediction import (
    HOUSE_EXAMPLE,
    HouseFeatures,
    PredictionResponse,
    RowPrediction,
)
from app.services.model import predict_many, predict_one

router = APIRouter()


@router.post("/predict_one_row", response_model=PredictionResponse)
def predict_one_row(house: HouseFeatures) -> PredictionResponse:
    requested_at = datetime.now(TIMEZONE)
    return PredictionResponse(prediccion=predict_one(house), timestamp=requested_at)


@router.post("/predict_multiple_rows", response_model=list[RowPrediction])
def predict_multiple_rows(
    houses: Annotated[
        list[HouseFeatures],
        Body(min_length=1, examples=[[HOUSE_EXAMPLE, {**HOUSE_EXAMPLE, "Id": 1462, "OverallQual": 8}]]),
    ],
) -> list[RowPrediction]:
    """Recibe un arreglo de viviendas y devuelve, en el mismo orden, un uuid,
    la predicción y el timestamp de la solicitud para cada una."""
    requested_at = datetime.now(TIMEZONE)
    return [
        RowPrediction(uuid=uuid4(), prediccion=price, timestamp=requested_at)
        for price in predict_many(houses)
    ]
