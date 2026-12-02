"""Parámetros del servicio: rutas del modelo y metadatos."""

from pathlib import Path
from zoneinfo import ZoneInfo

ROOT_DIR = Path(__file__).resolve().parents[2]
MODELS_DIR = ROOT_DIR / "models"

# InferencePipeline del proyecto house_pricing_A: selector de columnas +
# modelo champion (preprocesamiento + GradientBoosting + conversión a dólares)
MODEL_PATH = MODELS_DIR / "inference_pipeline.joblib"

APP_TITLE = "House Pricing A API"

# Zona horaria del timestamp de las predicciones
TIMEZONE = ZoneInfo("America/Guatemala")
