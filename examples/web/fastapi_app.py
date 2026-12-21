"""A minimal typed API example; replace the demo calculation with a real model."""

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="AI Engineering Practice API")


class PredictionRequest(BaseModel):
    features: list[float] = Field(min_length=1)


class PredictionResponse(BaseModel):
    prediction: float


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest) -> PredictionResponse:
    # This placeholder makes the request/response flow runnable without a model.
    return PredictionResponse(prediction=sum(request.features) / len(request.features))
