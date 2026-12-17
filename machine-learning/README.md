# Machine-learning component

This directory documents the advisory Random Forest classifier used in the Wazuh alert workflow.

The API receives Wazuh alert fields, extracts a small feature vector, and returns a prediction and an estimated attack probability. The result is attached to the incident context; it does not block or suppress alerts.

See [ml-service](ml-service/) for the FastAPI source, dependency versions, expected local model location, and endpoint details.

The trained model binary and datasets are excluded. Their provenance, redistribution rights, and compatibility should be checked before sharing them.