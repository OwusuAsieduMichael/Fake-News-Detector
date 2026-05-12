from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_analyze_returns_claims() -> None:
    response = client.post("/v1/analyze", json={"text": "Bank of Ghana denies viral note"})
    assert response.status_code == 200
    payload = response.json()
    assert payload["language"] == "en"
    assert len(payload["claims"]) == 1
