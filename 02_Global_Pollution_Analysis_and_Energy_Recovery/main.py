
from pathlib import Path

import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


# --------------------------------
# 1. Initialize FastAPI
# --------------------------------

app = FastAPI(
    title="Global Pollution Prediction API",
    description="Predict Air Pollution Index using Machine Learning",
    version="1.0.0"
)


# --------------------------------
# 2. Load the trained ML pipeline
# --------------------------------

MODEL_PATH = (
    Path(__file__).resolve().parent
    / "models"
    / "linear_regression_model.pkl"
)

try:
    model = joblib.load(MODEL_PATH)
except Exception as e:
    raise RuntimeError(f"Could not load model: {e}")


# --------------------------------
# 3. Define input data schema
# --------------------------------

class PollutionInput(BaseModel):

    year: int

    water_pollution_index: float
    soil_pollution_index: float

    industrial_waste_tons: float
    energy_recovered_gwh: float

    co2_emissions_mt: float
    renewable_energy_percent: float

    plastic_waste_tons: float
    energy_consumption_per_capita_mwh: float

    population_millions: float
    gdp_per_capita_usd: float


# --------------------------------
# 4. Home endpoint
# --------------------------------

@app.get("/")
def home():
    return {
        "message": "Global Pollution Prediction API is running!"
    }


# --------------------------------
# 5. Prediction endpoint
# --------------------------------

@app.post("/predict")
def predict(data: PollutionInput):

    try:

        # Convert API input into DataFrame
        input_data = pd.DataFrame([{
            "Year": data.year,
            "Water_Pollution_Index": data.water_pollution_index,
            "Soil_Pollution_Index": data.soil_pollution_index,
            "Industrial_Waste (in tons)": data.industrial_waste_tons,
            "Energy_Recovered (in GWh)": data.energy_recovered_gwh,
            "CO2_Emissions (in MT)": data.co2_emissions_mt,
            "Renewable_Energy (%)": data.renewable_energy_percent,
            "Plastic_Waste_Produced (in tons)": data.plastic_waste_tons,
            "Energy_Consumption_Per_Capita (in MWh)": data.energy_consumption_per_capita_mwh,
            "Population (in millions)": data.population_millions,
            "GDP_Per_Capita (in USD)": data.gdp_per_capita_usd
        }])

        # Make prediction
        prediction = model.predict(input_data)

        return {
            "predicted_air_pollution_index": round(float(prediction[0]), 2)
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )
