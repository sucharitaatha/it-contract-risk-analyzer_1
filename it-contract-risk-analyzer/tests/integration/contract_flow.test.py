import pytest
from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_contract_analysis_flow():
    # Simulate uploading a contract
    with open("tests/test_files/sample_contract.pdf", "rb") as file:
        response = client.post("/api/v1/contracts/upload", files={"file": file})
    
    assert response.status_code == 200
    assert "risk_score" in response.json()

    # Check the risk score returned
    risk_score = response.json()["risk_score"]
    assert risk_score in ["Low", "Medium", "High"]

    # Simulate querying the chatbot about the contract
    response = client.post("/api/v1/chatbot/query", json={"question": "What are the payment terms?"})
    
    assert response.status_code == 200
    assert "payment_terms" in response.json()