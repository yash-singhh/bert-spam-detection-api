from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_predict_spam():
    response = client.post("/api/v1/predict", json={"text": "Congratulations! You've won a lottery!"})
    assert response.status_code == 200
    assert "prediction" in response.json()

def test_predict_not_spam():
    response = client.post("/api/v1/predict", json={"text": "Hello, how are you?"})
    assert response.status_code == 200
    assert "prediction" in response.json()