import os
from pathlib import Path
import sys

import pytest


def test_fastapi_prediction_and_validation():
    pytest.importorskip("fastapi")
    pytest.importorskip("httpx")
    from fastapi.testclient import TestClient

    from examples.web.fastapi_app import app

    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.post("/predict", json={"features": [2, 4]}).json() == {
        "prediction": 3.0
    }
    assert client.post("/predict", json={"features": []}).status_code == 422


def test_flask_prediction_and_validation():
    pytest.importorskip("flask")

    from examples.web.flask_app import app

    client = app.test_client()
    assert client.get("/health").json == {"status": "ok"}
    assert client.post("/predict", json={"features": [2, 4]}).json == {
        "prediction": 3.0
    }
    assert client.post("/predict", json={"features": []}).status_code == 400


def test_django_health_endpoint():
    pytest.importorskip("django")
    project_dir = Path(__file__).parents[1] / "examples" / "web" / "django_project"
    sys.path.insert(0, str(project_dir))
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

    import django

    django.setup()
    from django.test import Client

    response = Client().get("/health/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
