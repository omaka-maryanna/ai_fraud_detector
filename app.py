from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
from datetime import datetime
import json
import os

model = joblib.load("models/fraud_model.pkl")

os.makedirs("logs", exist_ok=True)
log_file = "logs/predictions_log.jsonl"

app = FastAPI(
    title="AI Fraud Detection API",
    description="""
A Machine Learning API that detects whether a credit card transaction is **Fraudulent** or **Legitimate**.
""",
    version="1.0"
)

class Transaction(BaseModel):
    Time: float
    V1: float
    V2: float
    V3: float
    V4: float
    V5: float
    V6: float
    V7: float
    V8: float
    V9: float
    V10: float
    V11: float
    V12: float
    V13: float
    V14: float
    V15: float
    V16: float
    V17: float
    V18: float
    V19: float
    V20: float
    V21: float
    V22: float
    V23: float
    V24: float
    V25: float
    V26: float
    V27: float
    V28: float
    Amount: float

@app.post("/predict")
def predict(transaction: Transaction):
    df = pd.DataFrame([transaction.dict()])
    prediction = int(model.predict(df)[0])
    fraud_probability = float(model.predict_proba(df)[0][1])

    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "input": transaction.dict(),
        "prediction": prediction,
        "fraud_probability": fraud_probability
    }

    with open(log_file, "a") as f:
        f.write(json.dumps(log_entry) + "\n")

    return {
        "prediction": prediction,
        "fraud_probability": fraud_probability
    }

@app.get("/history")
def history(limit: int = 20):
    if not os.path.exists(log_file):
        return {"history": []}

    with open(log_file, "r") as f:
        lines = f.readlines()

    last_entries = lines[-limit:]
    history_data = [json.loads(line) for line in last_entries]

    return {"history": history_data}