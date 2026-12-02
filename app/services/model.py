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


def predict_one_row(house: HouseFeatures) -> float:
    """Predice SalePrice (en dólares) para una vivienda.

    Arma un DataFrame de una fila con los nombres originales de las columnas y
    se lo pasa al pipeline, que selecciona las 30 que usa, imputa los nulos,
    transforma y predice.
    """
    row = pd.DataFrame([house.model_dump(by_alias=True)])
    # Un null en una columna numérica llega como None (tipo object): se
    # convierte a float con NaN, como queda al leer el CSV con pandas.
    row[NUMERIC_COLUMNS] = row[NUMERIC_COLUMNS].astype(float)
    return float(pipeline.predict(row)[0])
