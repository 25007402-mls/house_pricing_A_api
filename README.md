# house_pricing_A_api

API en FastAPI para generar en línea predicciones de `SalePrice` con el modelo
campeón del proyecto [house_pricing_A](https://github.com/25007402-mls/house_pricing_A).

## Estructura

```
house_pricing_A_api/
├── app/
│   ├── main.py                 # Instancia de FastAPI y registro de rutas
│   ├── api/routes/
│   │   ├── health.py           # Estado del servicio y del modelo cargado
│   │   └── predict.py          # Predicción de SalePrice
│   ├── core/config.py          # Rutas del modelo, versión y metadatos
│   ├── schemas/prediction.py   # Esquemas Pydantic de entrada y salida
│   └── services/model.py       # Carga del modelo y predicción
├── models/                     # Aquí irá la copia del modelo champion
├── requirements.txt
├── CLAUDE.md                   # Contexto para sesiones de Claude Code
└── README.md
```

## Modelo

El API no depende de MLflow: usa una copia del modelo champion exportada desde
house_pricing_A a `models/inference_pipeline.joblib`. Para actualizar el modelo
se reemplaza ese archivo.

## Instalación

Desde la carpeta del proyecto, con Python 3.11:

```bash
pip install -r requirements.txt
```

Las versiones de numpy, pandas, scikit-learn, feature-engine y joblib deben ser
las mismas con las que se entrenó el modelo; si no, el `.joblib` puede no cargar.

## Ejecución

```bash
uvicorn app.main:app --reload
```

El API queda disponible en `http://127.0.0.1:8000` y la documentación
interactiva en `http://127.0.0.1:8000/docs`.

## Uso

**Salud del servicio**

```bash
curl http://127.0.0.1:8000/health
```

**Predicción** (`POST /predict`): recibe en JSON las 30 variables de
`MODEL_FEATURES` de una casa y devuelve el precio estimado en dólares.

```bash
curl -X POST http://127.0.0.1:8000/predict \
     -H "Content-Type: application/json" \
     -d @ejemplo.json
```

En Postman: método `POST`, URL `http://127.0.0.1:8000/predict`, pestaña
*Body* → *raw* → *JSON*, y pegar los datos de la casa. La colección para
importar se agregará más adelante.
