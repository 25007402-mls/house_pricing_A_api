"""Carga del modelo (models/inference_pipeline.joblib) y predicción."""

import joblib
import pandas as pd

from app.core.config import MODEL_PATH
from app.schemas.prediction import HouseFeatures

# Se carga una sola vez, al iniciar el servicio.
pipeline = joblib.load(MODEL_PATH)

# Columnas numéricas de la entrada (campos int o float del esquema).
NUMERIC_COLUMNS = [
    field.alias or name
    for name, field in HouseFeatures.model_fields.items()
    if field.annotation in (int | None, float | None)
]


def predict_many(houses: list[HouseFeatures]) -> list[float]:
    """Predice SalePrice (en dólares) para varias viviendas, en el mismo orden.

    Arma un DataFrame con una fila por vivienda y los nombres originales de las
    columnas, y se lo pasa al pipeline, que selecciona las 30 que usa, imputa
    los nulos, transforma y predice.
    """
    rows = pd.DataFrame([house.model_dump(by_alias=True) for house in houses])
    # Un null en una columna numérica llega como None (tipo object): se
    # convierte a float con NaN, como queda al leer el CSV con pandas.
    rows[NUMERIC_COLUMNS] = rows[NUMERIC_COLUMNS].astype(float)
    return [float(price) for price in pipeline.predict(rows)]


def predict_one(house: HouseFeatures) -> float:
    """Predice SalePrice (en dólares) para una vivienda."""
    return predict_many([house])[0]
