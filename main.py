from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

# 1. Define the Input Schema (Validation)
class IrisInput(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

# 2. Initialize App
app = FastAPI(title="ML Model Serving")

# 3. Define the Prediction Endpoint
@app.post("/predict")
def predict(data: IrisInput):
    # In a real app, you would load your model here:
    # model = joblib.load("model.pkl")
    # prediction = model.predict([[data.sepal_length, ...]])
    
    # Mock prediction logic for demonstration
    prediction = "setosa" if data.petal_width < 1.0 else "versicolor"
    
    return {
        "prediction": prediction,
        "input_received": data.dict()
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
