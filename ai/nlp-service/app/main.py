from typing import Any

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="GDTP NLP Service", version="0.1.0")

SUPPORTED_LANGUAGES = ("en", "tw", "ga", "ee", "ha", "pcm")


class AnalyzeRequest(BaseModel):
    text: str = Field(min_length=1)
    language_hint: str | None = None


class ClaimSpan(BaseModel):
    text: str
    start: int
    end: int


class AnalyzeResponse(BaseModel):
    language: str
    claims: list[ClaimSpan]
    entities: list[dict[str, Any]]
    patterns: dict[str, float]
    model_bundle_version: str = "nlp-stub-0.1.0"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "nlp-service"}


@app.post("/v1/analyze", response_model=AnalyzeResponse)
def analyze(request: AnalyzeRequest) -> AnalyzeResponse:
    language = request.language_hint or "en"
    if language not in SUPPORTED_LANGUAGES:
        language = "en"

    text = request.text.strip()
    end = min(280, len(text))
    return AnalyzeResponse(
        language=language,
        claims=[ClaimSpan(text=text[:end], start=0, end=end)],
        entities=[],
        patterns={"clickbait": 0.0, "urgency": 0.0},
    )
