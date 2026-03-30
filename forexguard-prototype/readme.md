# ForexGuard Prototype

A lightweight real-time anomaly detection prototype for suspicious forex trader behavior.

## Features
- Synthetic dataset generation (50,000 events)
- Basic feature engineering
- Isolation Forest anomaly detection
- FastAPI inference endpoint
- Simulated real-time scoring via API calls

## Tech Stack
- Python
- Pandas
- Scikit-learn
- FastAPI

## Setup
```bash
pip install -r requirements.txt
python generate_data.py
python train_model.py
uvicorn app:app --reload
```

## API Usage
POST /predict
Example payload:

{
  "login_hour": 3,
  "trade_volume": 50000,
  "deposit_amount": 100,
  "withdrawal_amount": 10000,
  "session_duration": 5,
  "withdraw_deposit_ratio": 99,
  "is_night_login": 1
}

## Design Choices
- Used Isolation Forest as unsupervised baseline
- Minimal behavioral features
- FastAPI for easy deployment/demo
- Real-time behavior simulated through per-event API scoring

## Limitations
- No Kafka integration
- No deep learning model
- Synthetic data only
- Simplified anomaly explanations

## Future Improvements
- Kafka/Redpanda streaming
- LSTM autoencoder
- SHAP explainability
- Docker deployment