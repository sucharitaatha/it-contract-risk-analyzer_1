from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_upload_contract():
    with open("test_contract.pdf", "rb") as file:
        response = client.post("/api/v1/contracts/upload", files={"file": file})
    assert response.status_code == 200
    assert "risk_score" in response.json()

def test_chatbot_inquiry():
    response = client.post("/api/v1/chatbot/inquire", json={"question": "What are the payment terms?"})
    assert response.status_code == 200
    assert "response" in response.json()