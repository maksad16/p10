from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_predict_valid():
    """Test that valid input returns a 200 OK and a prediction."""
    payload = {
        "sepal_length": 5.1,
        "sepal_width": 3.5,
        "petal_length": 1.4,
        "petal_width": 0.2
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    assert response.json()["prediction"] == "setosa"

def test_predict_invalid():
    """Test that sending a string instead of a float returns 422 Error."""
    payload = {
        "sepal_length": "invalid_string", 
        "sepal_width": 3.5,
        "petal_length": 1.4,
        "petal_width": 0.2
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 422
