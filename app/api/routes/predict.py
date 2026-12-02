"""Predicción de SalePrice para una vivienda (POST /predict_one_row)."""

from datetime import datetime

from fastapi import APIRouter

from app.core.config import TIMEZONE
from app.schemas.prediction import HouseFeatures, PredictionResponse
from app.services.model import predict_one_row as predict_house

router = APIRouter()


@router.post("/predict_one_row", response_model=PredictionResponse)
def predict_one_row(house: HouseFeatures) -> PredictionResponse:
    requested_at = datetime.now(TIMEZONE)
    return PredictionResponse(prediccion=predict_house(house), timestamp=requested_at)
