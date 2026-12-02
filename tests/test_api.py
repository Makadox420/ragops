from fastapi.testclient import TestClient

from src.api import app

client = TestClient(app)


def test_health_and_answer_api():
    health = client.get("/health")
    assert health.status_code == 200
    assert health.json()["prompt_version"] == "answer_v1"
    response = client.post("/answer", json={"question": "When are expense receipts due?"})
    assert response.status_code == 200
    assert response.json()["citations"] == ["expense-policy"]
