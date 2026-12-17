# FastAPI Random Forest service

This application exposes the Wazuh-oriented Random Forest baseline through FastAPI.

## Endpoints

- `GET /health` — reports whether the application and model loaded.
- `POST /predict` — accepts six engineered features.
- `POST /predict-alert` — accepts a Wazuh `all_fields` object, extracts the features, and returns a prediction plus those features.

## Feature set

- `rule_level`
- `full_log_present`
- `full_log_length`
- `data_present`
- `data_key_count`
- `predecoder_present`

The response includes `prediction`, `attack_probability`, and `advisory_only`. The output is decision support only; it must not automatically block traffic or trigger consequential response actions.

## Model artifact

The trained model is not included. The source expects a local artifact at:

`machine-learning/data/ait_ads/models/random_forest_baseline.joblib`

The artifact is excluded by `.gitignore`. Obtain or train a model using data you are authorized to use, and place it at that path before starting the API. Only load joblib/pickle files from sources you trust.

## Dependencies and runtime

The working Wazuh VM used Python **3.14.4**. `requirements.txt` records the direct package versions observed in that environment.

## Run

Create and activate a virtual environment, install the listed requirements, provide the local model artifact, then run the ASGI app as `main:app` with Uvicorn. The project lab used port `8000`.

Restrict the endpoint to a trusted lab network or add authentication and transport protection before exposing it beyond the isolated environment.

## Evaluation status

The evidence confirms one ML prediction was attached to a sample TheHive alert (`benign`, 27.94% attack probability, advisory-only). Final train/test sizes, confusion matrix, precision, recall and F1-score for this Wazuh-oriented model were not available. Do not attribute metrics from separate CIC-IDS2017 experiments to this model.