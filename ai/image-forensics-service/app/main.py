from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="GDTP Image Forensics Service", version="0.1.0")


class ForensicsRequest(BaseModel):
    storage_key: str = Field(min_length=1)


class ForensicsResponse(BaseModel):
    manipulated_screenshot_risk: float
    reused_image_risk: float
    reverse_search_hits: list[dict[str, str]]
    model_bundle_version: str = "forensics-stub-0.1.0"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "image-forensics-service"}


@app.post("/v1/analyze", response_model=ForensicsResponse)
def analyze(_: ForensicsRequest) -> ForensicsResponse:
    return ForensicsResponse(
        manipulated_screenshot_risk=0.0,
        reused_image_risk=0.0,
        reverse_search_hits=[],
    )
