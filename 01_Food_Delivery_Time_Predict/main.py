
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
from pathlib import Path

# Initialize FastAPI
app = FastAPI(
    title="Food Delivery Time Prediction API",
    description="Predict food delivery time using Machine Learning",
    version="1.0"
)

# Load trained ML model
MODEL_PATH = Path(__file__).resolve().parent / "models" / "food_delivery_model.pkl"

model = joblib.load(MODEL_PATH)


# Define input features
class DeliveryInput(BaseModel):
    Distance: float
    Weather_Conditions: str
    Traffic_Conditions: str
    Delivery_Person_Experience: float
    Order_Priority: str
    Order_Time: str
    Vehicle_Type: str
    Restaurant_Rating: float
    Order_Cost: float


# Home route
@app.get("/")
def home():
    return {
        "message": "Food Delivery Time Prediction API is running!"
    }


# Prediction route
@app.post("/predict")
def predict_delivery_time(data: DeliveryInput):

    # Convert input data into DataFrame
    input_data = pd.DataFrame([data.model_dump()])

    # Make prediction
    prediction = model.predict(input_data)

    # Return prediction
    return {
        "predicted_delivery_time": round(float(prediction[0]), 2),
        "unit": "minutes"
    }
