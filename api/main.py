from fastapi import FastAPI
import mlflow.sklearn
import pandas as pd

app = FastAPI()

import joblib
model = joblib.load("model.pkl")

@app.get("/")
def home():
    return {"message": "IPL Prediction API Running"}

@app.post("/predict")
def predict(data: dict):
    df = pd.DataFrame([data])
    pred = model.predict(df)[0]

    team1 = data["team1"]
    team2 = data["team2"]

    # Force winner to be one of the two teams
    if pred != team1 and pred != team2:
        pred = team1  # fallback (or choose randomly)

    return {"winner": int(pred)}