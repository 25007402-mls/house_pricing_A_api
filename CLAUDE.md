# CLAUDE.md — house_pricing_A_api

Contexto para sesiones de Claude Code que trabajen en esta carpeta.

## Qué es

API en **FastAPI** para generar predicciones en línea de `SalePrice` (Kaggle House
Prices) con el modelo campeón del proyecto hermano **house_pricing_A**
(`../house_pricing_A`, repo https://github.com/25007402-mls/house_pricing_A).

- Carpeta **hermana** de house_pricing_A y **repositorio git independiente**
  (remoto `origin` = https://github.com/25007402-mls/house_pricing_A_api, rama
  `main`; no hacer push sin que el usuario lo pida).
- Es un proyecto de clase: el usuario replica los pasos de su maestro. Antes de
  agregar extras (Dockerfile, tests, entorno nuevo, Postman, CI) **preguntar**.

## Estado actual

Implementado y probado (local, con el entorno `env_house_pricing_a`):

- `POST /saludar`: ejemplo de clase; body `{"name": ...}` → `{"mensaje": "Hola <name>, un saludo"}`.
- `POST /predict_one_row`: body = una fila cruda con los nombres de `test.csv`
  (80 columnas, todas opcionales y con `null`; llaves desconocidas → 422; `{}`
  se acepta y predice con imputación, igual que en la versión del maestro).
  Respuesta `{"prediccion": float, "timestamp": hora de Guatemala}`. Verificado:
  las 1,459 filas de test.csv dan las mismas predicciones que el pipeline por lote.
- `POST /predict_multiple_rows`: body = arreglo de filas como las de
  `/predict_one_row` (mínimo 1); respuesta = arreglo `[{"uuid", "prediccion",
  "timestamp"}]` en el mismo orden, uuid4 por fila y el mismo timestamp para el
  lote. Una sola llamada al modelo (`predict_many`).
- `models/inference_pipeline.joblib` copiado y versionado; se carga al iniciar.
- Pendiente: `GET /health` (solo docstring), entorno propio.

```
house_pricing_A_api/
├── app/
│   ├── main.py                 # Instancia de FastAPI y registro de rutas
│   ├── api/routes/
│   │   ├── saludar.py          # POST /saludar: ejemplo de clase
│   │   ├── health.py           # GET /health: estado del servicio y del modelo cargado
│   │   └── predict.py          # POST /predict_one_row y /predict_multiple_rows
│   ├── core/config.py          # Rutas del modelo, versión y metadatos
│   ├── schemas/prediction.py   # Esquemas Pydantic de entrada y salida
│   ├── schemas/saludo.py       # Esquemas de /saludar
│   └── services/model.py       # Carga del modelo y predicción
├── models/                     # Copia del modelo champion (.joblib)
├── requirements.txt
├── CLAUDE.md
└── README.md
```

Decisiones ya tomadas por el usuario:
- Framework: **FastAPI**, servido con `uvicorn app.main:app --reload`.
- Modelo: **copia** del champion dentro de `models/` (sin depender de MLflow;
  fácil de empaquetar en Docker). Extras iniciales: solo README.

## El modelo

- Archivo a copiar: `../house_pricing_A/models/inference_pipeline.joblib`
  (no está versionado allá; se regenera con su notebook 4.0). Equivale al alias
  `models:/house_pricing_A@champion` del registro MLflow de ese proyecto.
- Contenido: `Pipeline[selector FunctionTransformer(itemgetter(MODEL_FEATURES)),
  TransformedTargetRegressor(log1p/expm1) sobre (pipeline feature-engine + GradientBoostingRegressor)]`.
- **Entrada**: DataFrame con columnas crudas de `train.csv` (al menos las 30 de
  `MODEL_FEATURES`; nulos permitidos, el pipeline imputa). **Salida**: precio en dólares.
- Dependencias para deserializarlo (verificado): solo `sklearn`, `feature_engine`,
  `numpy` y `operator` (stdlib). **No** requiere ningún paquete propio.
- Versiones que deben coincidir con el entrenamiento (fijadas en requirements.txt):
  numpy 2.4.6, pandas 3.1.0, scikit-learn 1.9.1, feature-engine 1.9.4, joblib 1.6.0.
- Métricas de validación del champion (GradientBoosting): RMSE ≈ $27,093, NRMSE 0.0382.

`MODEL_FEATURES` (30, de `../house_pricing_A/pipeline_config.yaml`):

- Numéricas: GrLivArea, GarageArea, TotalBsmtSF, 1stFlrSF, YearBuilt, YearRemodAdd,
  GarageYrBlt, MasVnrArea, BsmtFinSF1, LotFrontage, OverallQual, GarageCars,
  FullBath, TotRmsAbvGrd, MSSubClass, Fireplaces, OverallCond, HalfBath,
  BedroomAbvGr, BsmtFullBath.
- Categóricas: Neighborhood, ExterQual, BsmtQual, KitchenQual, GarageFinish,
  FireplaceQu, Foundation, GarageType, BsmtFinType1, HeatingQC.
- Ojo: `1stFlrSF` no es identificador válido en Python → en Pydantic usar un
  alias (p. ej. campo `FirstFlrSF` con `alias="1stFlrSF"`).

## Próximos pasos (cuando el usuario los pida)

1. Decidir entorno (aún no hay uno propio; el de entrenamiento es `env_house_pricing_a`).
2. Implementar `GET /health`.
3. Más adelante: Dockerfile.

## Reglas de trabajo del usuario

- Responder en **español**; texto claro y profesional.
- No asumir decisiones metodológicas o de diseño: **preguntar**.
- Todo desarrollo nuevo en una **rama aparte**; merge a `main` solo cuando
  funcione y el usuario lo apruebe. No hacer push sin confirmación.
- Si se instala una librería nueva, agregarla a `requirements.txt`.
- No incluir rutas absolutas locales en archivos versionados.

## Peculiaridades del entorno (Windows)

- Conda con **OpenBLAS** (`libblas=*=*openblas`); MKL tumbaba el kernel.
- **Smart App Control** está activo y a veces bloquea DLLs/.pyd la primera vez
  ("An Application Control policy has blocked this file"): reintentar funciona.
  No cambiar la configuración de seguridad.
- `python` no está en el PATH del shell de Claude: usar el `python.exe` del
  entorno conda directamente.
- No hay GitHub CLI (`gh`); los PR se crean en el navegador.
- Docker Desktop está instalado (por usuario) y funcionando.
