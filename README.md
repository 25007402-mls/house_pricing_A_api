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
│   │   └── predict.py          # POST /predict_one_row y /predict_multiple_rows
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

**Predicción de una vivienda** (`POST /predict_one_row`): recibe en JSON una
fila cruda de la tabla, con los mismos nombres de columna de `test.csv` (por
ejemplo `"1stFlrSF"`). Se pueden mandar las 80 columnas o solo algunas; todas
aceptan `null`. El pipeline toma las 30 de `MODEL_FEATURES`, imputa los
faltantes y predice. Una llave que no existe en la tabla devuelve error 422.

```json
{"Id": 1461, "MSSubClass": 20, "MSZoning": "RH", "LotFrontage": 80.0, "...": "..."}
```

Respuesta: el precio estimado en dólares y la fecha y hora de la solicitud, en hora de Guatemala (UTC-6).

```json
{"prediccion": 123015.07, "timestamp": "2026-11-24T20:21:02.318188-06:00"}
```

En Postman: método `POST`, URL `http://127.0.0.1:8000/predict_one_row`, pestaña
*Body* → *raw* → *JSON*, y pegar los datos de la casa. En `/docs` el endpoint
trae un ejemplo completo (la primera fila de `test.csv`).

**Predicción de varias viviendas** (`POST /predict_multiple_rows`): recibe un
arreglo JSON de viviendas, cada una con el mismo formato de `/predict_one_row`,
y las predice todas en una sola llamada al modelo.

```json
[
  {"Id": 1461, "MSSubClass": 20, "...": "..."},
  {"Id": 1462, "MSSubClass": 20, "...": "..."}
]
```

Responde un arreglo con un resultado por vivienda, en el mismo orden: un `uuid`
aleatorio, la predicción y el timestamp de la solicitud (igual para todo el lote).

```json
[
  {"uuid": "bd6cf9f6-b309-4677-af71-3ab9921eb788", "prediccion": 123015.07, "timestamp": "2026-12-01T18:32:02.386911-06:00"},
  {"uuid": "509c2da6-3e9f-4cfd-aa8a-e2e9cd318095", "prediccion": 152817.85, "timestamp": "2026-12-01T18:32:02.386911-06:00"}
]
```

Si el arreglo viene vacío o alguna vivienda es inválida, responde 422 y no
predice ninguna; el error indica la posición, por ejemplo `["body", 1, "GrLivAre"]`.
