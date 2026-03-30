import pandas as pd
import joblib
from sklearn.ensemble import IsolationForest

# Load data
df = pd.read_csv("synthetic_forex_events.csv")

features = [
    "login_hour",
    "trade_volume",
    "deposit_amount",
    "withdrawal_amount",
    "session_duration",
    "withdraw_deposit_ratio",
    "is_night_login",
]

X = df[features]

# Baseline anomaly model
model = IsolationForest(contamination=0.02, random_state=42)
model.fit(X)

joblib.dump(model, "model.pkl")
print("Model saved as model.pkl")