from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
import joblib

app = FastAPI(title="ForexGuard Minimal API")
model = joblib.load("model.pkl")


class EventInput(BaseModel):
    login_hour: int
    trade_volume: float
    deposit_amount: float
    withdrawal_amount: float
    session_duration: float
    withdraw_deposit_ratio: float
    is_night_login: int


@app.get("/")
def home():
    return {"message": "ForexGuard API running"}


@app.post("/predict")
def predict(event: EventInput):
    data = np.array([[
        event.login_hour,
        event.trade_volume,
        event.deposit_amount,
        event.withdrawal_amount,
        event.session_duration,
        event.withdraw_deposit_ratio,
        event.is_night_login,
    ]])

    pred = model.predict(data)[0]
    score = float(model.decision_function(data)[0])

    return {
        "anomaly": True if pred == -1 else False,
        "anomaly_score": score,
        "risk_alert": "Suspicious behavior detected" if pred == -1 else "Normal",
    }