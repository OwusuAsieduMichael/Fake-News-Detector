from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="GDTP Deepfake Service", version="0.1.0")


class DeepfakeRequest(BaseModel):
    storage_key: str = Field(min_length=1)


class DeepfakeResponse(BaseModel):
    deepfake_risk: float
    face_inconsistency: float
    lip_sync_anomaly: float
    voice_clone_risk: float
    model_bundle_version: str = "deepfake-stub-0.1.0"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "deepfake-service"}


@app.post("/v1/analyze", response_model=DeepfakeResponse)
def analyze(_: DeepfakeRequest) -> DeepfakeResponse:
    return DeepfakeResponse(
        deepfake_risk=0.0,
        face_inconsistency=0.0,
        lip_sync_anomaly=0.0,
        voice_clone_risk=0.0,
    )
