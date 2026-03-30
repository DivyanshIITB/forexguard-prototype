import pandas as pd
import numpy as np

np.random.seed(42)
N = 50000

# Basic synthetic behavior data
user_id = np.random.randint(1000, 5000, N)
login_hour = np.random.randint(0, 24, N)
trade_volume = np.random.exponential(scale=1000, size=N)
deposit_amount = np.random.exponential(scale=500, size=N)
withdrawal_amount = np.random.exponential(scale=400, size=N)
session_duration = np.random.normal(loc=30, scale=10, size=N)

# Inject a few anomalies
anomaly_idx = np.random.choice(N, size=1000, replace=False)
trade_volume[anomaly_idx] *= 10
withdrawal_amount[anomaly_idx] *= 8


df = pd.DataFrame({
    "user_id": user_id,
    "login_hour": login_hour,
    "trade_volume": trade_volume,
    "deposit_amount": deposit_amount,
    "withdrawal_amount": withdrawal_amount,
    "session_duration": session_duration,
})

# Minimal feature engineering
df["withdraw_deposit_ratio"] = df["withdrawal_amount"] / (df["deposit_amount"] + 1)
df["is_night_login"] = (df["login_hour"] < 6).astype(int)

df.to_csv("synthetic_forex_events.csv", index=False)
print("Dataset saved as synthetic_forex_events.csv")