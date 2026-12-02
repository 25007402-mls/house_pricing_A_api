"""Esquemas Pydantic de entrada y salida de POST /predict_one_row y
POST /predict_multiple_rows.

Cada vivienda de la entrada es una fila cruda de la tabla de Kaggle House Prices: las 80 columnas
de test.csv (79 variables + Id), con los mismos nombres. Todas son opcionales y
aceptan null, porque el pipeline imputa los faltantes; el pipeline solo usa las
30 de MODEL_FEATURES y descarta las demás. No se aceptan llaves desconocidas,
para detectar errores de escritura en los nombres.

Los nombres que empiezan con número (1stFlrSF, 2ndFlrSF, 3SsnPorch) no son
identificadores válidos en Python: en el JSON se usan tal cual (alias) y en el
código como FirstFlrSF, SecondFlrSF y ThreeSsnPorch.
"""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

# Fila 1 de test.csv (Id 1461), usada como ejemplo en /docs.
HOUSE_EXAMPLE = {
    "Id": 1461,
    "MSSubClass": 20,
    "MSZoning": "RH",
    "LotFrontage": 80.0,
    "LotArea": 11622,
    "Street": "Pave",
    "Alley": None,
    "LotShape": "Reg",
    "LandContour": "Lvl",
    "Utilities": "AllPub",
    "LotConfig": "Inside",
    "LandSlope": "Gtl",
    "Neighborhood": "NAmes",
    "Condition1": "Feedr",
    "Condition2": "Norm",
    "BldgType": "1Fam",
    "HouseStyle": "1Story",
    "OverallQual": 5,
    "OverallCond": 6,
    "YearBuilt": 1961,
    "YearRemodAdd": 1961,
    "RoofStyle": "Gable",
    "RoofMatl": "CompShg",
    "Exterior1st": "VinylSd",
    "Exterior2nd": "VinylSd",
    "MasVnrType": None,
    "MasVnrArea": 0.0,
    "ExterQual": "TA",
    "ExterCond": "TA",
    "Foundation": "CBlock",
    "BsmtQual": "TA",
    "BsmtCond": "TA",
    "BsmtExposure": "No",
    "BsmtFinType1": "Rec",
    "BsmtFinSF1": 468,
    "BsmtFinType2": "LwQ",
    "BsmtFinSF2": 144,
    "BsmtUnfSF": 270,
    "TotalBsmtSF": 882,
    "Heating": "GasA",
    "HeatingQC": "TA",
    "CentralAir": "Y",
    "Electrical": "SBrkr",
    "1stFlrSF": 896,
    "2ndFlrSF": 0,
    "LowQualFinSF": 0,
    "GrLivArea": 896,
    "BsmtFullBath": 0,
    "BsmtHalfBath": 0,
    "FullBath": 1,
    "HalfBath": 0,
    "BedroomAbvGr": 2,
    "KitchenAbvGr": 1,
    "KitchenQual": "TA",
    "TotRmsAbvGrd": 5,
    "Functional": "Typ",
    "Fireplaces": 0,
    "FireplaceQu": None,
    "GarageType": "Attchd",
    "GarageYrBlt": 1961.0,
    "GarageFinish": "Unf",
    "GarageCars": 1,
    "GarageArea": 730,
    "GarageQual": "TA",
    "GarageCond": "TA",
    "PavedDrive": "Y",
    "WoodDeckSF": 140,
    "OpenPorchSF": 0,
    "EnclosedPorch": 0,
    "3SsnPorch": 0,
    "ScreenPorch": 120,
    "PoolArea": 0,
    "PoolQC": None,
    "Fence": "MnPrv",
    "MiscFeature": None,
    "MiscVal": 0,
    "MoSold": 6,
    "YrSold": 2010,
    "SaleType": "WD",
    "SaleCondition": "Normal",
}


class HouseFeatures(BaseModel):
    """Una vivienda: columnas crudas de test.csv."""

    model_config = ConfigDict(
        extra="forbid",
        json_schema_extra={"examples": [HOUSE_EXAMPLE]},
    )

    Id: int | None = None
    MSSubClass: int | None = None
    MSZoning: str | None = None
    LotFrontage: float | None = None
    LotArea: int | None = None
    Street: str | None = None
    Alley: str | None = None
    LotShape: str | None = None
    LandContour: str | None = None
    Utilities: str | None = None
    LotConfig: str | None = None
    LandSlope: str | None = None
    Neighborhood: str | None = None
    Condition1: str | None = None
    Condition2: str | None = None
    BldgType: str | None = None
    HouseStyle: str | None = None
    OverallQual: int | None = None
    OverallCond: int | None = None
    YearBuilt: int | None = None
    YearRemodAdd: int | None = None
    RoofStyle: str | None = None
    RoofMatl: str | None = None
    Exterior1st: str | None = None
    Exterior2nd: str | None = None
    MasVnrType: str | None = None
    MasVnrArea: float | None = None
    ExterQual: str | None = None
    ExterCond: str | None = None
    Foundation: str | None = None
    BsmtQual: str | None = None
    BsmtCond: str | None = None
    BsmtExposure: str | None = None
    BsmtFinType1: str | None = None
    BsmtFinSF1: int | None = None
    BsmtFinType2: str | None = None
    BsmtFinSF2: int | None = None
    BsmtUnfSF: int | None = None
    TotalBsmtSF: int | None = None
    Heating: str | None = None
    HeatingQC: str | None = None
    CentralAir: str | None = None
    Electrical: str | None = None
    FirstFlrSF: int | None = Field(default=None, alias="1stFlrSF")
    SecondFlrSF: int | None = Field(default=None, alias="2ndFlrSF")
    LowQualFinSF: int | None = None
    GrLivArea: int | None = None
    BsmtFullBath: int | None = None
    BsmtHalfBath: int | None = None
    FullBath: int | None = None
    HalfBath: int | None = None
    BedroomAbvGr: int | None = None
    KitchenAbvGr: int | None = None
    KitchenQual: str | None = None
    TotRmsAbvGrd: int | None = None
    Functional: str | None = None
    Fireplaces: int | None = None
    FireplaceQu: str | None = None
    GarageType: str | None = None
    GarageYrBlt: float | None = None
    GarageFinish: str | None = None
    GarageCars: int | None = None
    GarageArea: int | None = None
    GarageQual: str | None = None
    GarageCond: str | None = None
    PavedDrive: str | None = None
    WoodDeckSF: int | None = None
    OpenPorchSF: int | None = None
    EnclosedPorch: int | None = None
    ThreeSsnPorch: int | None = Field(default=None, alias="3SsnPorch")
    ScreenPorch: int | None = None
    PoolArea: int | None = None
    PoolQC: str | None = None
    Fence: str | None = None
    MiscFeature: str | None = None
    MiscVal: int | None = None
    MoSold: int | None = None
    YrSold: int | None = None
    SaleType: str | None = None
    SaleCondition: str | None = None


class PredictionResponse(BaseModel):
    """Precio estimado y momento en que se solicitó la predicción."""

    prediccion: float = Field(description="SalePrice estimado, en dólares")
    timestamp: datetime = Field(description="Fecha y hora de la solicitud, en hora de Guatemala")


class RowPrediction(BaseModel):
    """Resultado de una vivienda en POST /predict_multiple_rows."""

    uuid: UUID = Field(description="Identificador único de esta predicción")
    prediccion: float = Field(description="SalePrice estimado, en dólares")
    timestamp: datetime = Field(description="Fecha y hora de la solicitud, en hora de Guatemala")
