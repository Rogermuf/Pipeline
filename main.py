from typing import Optional

import boto3
import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from pydantic import BaseModel


BUCKET = "fraude-modelo-roger727"
REGION = "us-east-2"

CATEGORICAS = ["ProductCD","card4","card6","P_emaildomain",
              "M4", "DeviceType", "id_30", "id_31"]

s3 = boto3.client("s3", region_name=REGION)
s3.download_file(BUCKET, "modelo/modelo_arbol.joblib", "modelo_arbol.joblib")
s3.download_file(BUCKET, "modelo/preprocesador.joblib", "preprocesador.joblib")

modelo = joblib.load("modelo_arbol.joblib")
prep = joblib.load("preprocesador.joblib")
COLUMNAS = list(prep.feature_names_in_)

app = FastAPI()

class Transaccion(BaseModel):
    TransactionAmt: float
    hora_aprox: int
    tiene_identidad: int = 0
    ProductCD: Optional[str] = None
    card4: Optional[str] = None
    card6: Optional[str] = None
    P_emaildomain: Optional[str] = None
    M4: Optional[str] = None
    DeviceType: Optional[str] = None
    id_30: Optional[str] = None
    id_31: Optional[str] = None

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def inicio():
    return FileResponse("static/index.html")


@app.post("/predecir")
def predecir(t: Transaccion):
    fila = {c: np.nan for c in COLUMNAS}
    
    for campo, valor in t.model_dump().items():
        if valor is not None:
            fila[campo] = valor 

    fila["log_monto"] = np.log1p(t.TransactionAmt)
    

    df = pd.DataFrame([fila])
    df[CATEGORICAS] = df[CATEGORICAS].astype(object)

    X = prep.transform(df)
    clase = int(modelo.predict(X)[0])
    prob_fraude = float(modelo.predict_proba(X)[0,1])

    return{
        "prediccion": clase,
        "etiqueta": "FRAUDE" if clase == 1 else "LEGÍTIMA",
        "probabilidad_fraude": round(prob_fraude, 4),
    }

