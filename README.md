# house_pricing_A_api

API en FastAPI para generar en línea predicciones de `SalePrice` con el modelo
campeón del proyecto [house_pricing_A](https://github.com/25007402-mls/house_pricing_A).

## Estructura

```
house_pricing_A_api/
├── app/
│   ├── main.py          # Instancia FastAPI y registro de routers
│   ├── config.py        # Rutas y configuración
│   ├── schemas.py       # Esquemas Pydantic de entrada/salida
│   ├── model.py         # Carga del modelo y predicción
│   └── routers/
│       ├── health.py    # GET /health
│       └── predict.py   # POST /predict
├── models/              # Copia exportada del modelo champion (.joblib)
├── postman/             # Colección de Postman para probar el API
├── tests/               # Pruebas con TestClient
├── Dockerfile
├── requirements.txt
└── README.md
```

## Modelo

El API no depende de MLflow: usa una copia del modelo champion exportada desde
house_pricing_A a `models/`. Para actualizar el modelo se reemplaza ese archivo.
