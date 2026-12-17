from pathlib import Path

import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException, Body
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "data/ait_ads/models/random_forest_baseline.joblib"

# The serialized model is intentionally excluded from this public repository.
# Place a trusted, compatible model artifact at MODEL_PATH before starting the API.
model = joblib.load(MODEL_PATH)

FEATURES = [
    "rule_level",
    "full_log_present",
    "full_log_length",
    "data_present",
    "data_key_count",
    "predecoder_present",
]

app = FastAPI(
    title="SOC ML Prediction API",
    description="Random Forest-based Wazuh alert classification",
    version="1.0.0",
)


class AlertFeatures(BaseModel):
    rule_level: int = Field(ge=0)
    full_log_present: int = Field(ge=0, le=1)
    full_log_length: int = Field(ge=0)
    data_present: int = Field(ge=0, le=1)
    data_key_count: int = Field(ge=0)
    predecoder_present: int = Field(ge=0, le=1)


def make_prediction(features):
    row = pd.DataFrame([features], columns=FEATURES)

    prediction = model.predict(row)[0]
    probabilities = model.predict_proba(row)[0]

    attack_index = list(model.classes_).index("attack")
    attack_probability = float(probabilities[attack_index])

    return {
        "prediction": prediction,
        "attack_probability": round(attack_probability, 4),
        "advisory_only": True,
    }


def extract_features(alert):
    rule = alert.get("rule") or {}
    data = alert.get("data") or {}
    predecoder = alert.get("predecoder") or {}
    full_log = alert.get("full_log") or ""

    if rule.get("level") is None:
        raise ValueError("Wazuh alert is missing rule.level")

    return {
        "rule_level": int(rule["level"]),
        "full_log_present": int(bool(full_log)),
        "full_log_length": len(full_log),
        "data_present": int(bool(data)),
        "data_key_count": len(data),
        "predecoder_present": int(bool(predecoder)),
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model": "RandomForestClassifier",
        "model_loaded": True,
    }


@app.post("/predict")
def predict(features: AlertFeatures):
    try:
        return make_prediction(features.model_dump())
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.post("/predict-alert")
def predict_alert(alert: dict = Body(...)):
    try:
        features = extract_features(alert)
        result = make_prediction(features)

        return {
            **result,
            "extracted_features": features,
        }

    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
