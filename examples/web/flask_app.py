"""A minimal Flask JSON API example; replace the demo calculation with a model."""

from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.post("/predict")
def predict():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify(error="Request body must be a JSON object"), 400

    features = payload.get("features")
    if (
        not isinstance(features, list)
        or not features
        or any(isinstance(value, bool) or not isinstance(value, (int, float)) for value in features)
    ):
        return jsonify(error="'features' must be a non-empty list of numbers"), 400

    # This placeholder makes the request/response flow runnable without a model.
    return jsonify(prediction=sum(features) / len(features))
