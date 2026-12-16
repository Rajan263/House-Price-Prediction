from pathlib import Path

import joblib
from fastapi import FastAPI, HTTPException

from backend.schemas import HouseInput
from backend.data_preparation import prepare_house_data


# --------------------------------
# PROJECT PATHS
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "Models" / "house_price_model.joblib"


# --------------------------------
# LOAD TRAINED MODEL
# --------------------------------

model = joblib.load(MODEL_PATH)

# Get expected model features
expected_features = list(model.feature_names_in_)


# --------------------------------
# CREATE FASTAPI APPLICATION
# --------------------------------

app = FastAPI(
    title="House Price Prediction API",
    description="House price prediction using a trained XGBoost model",
    version="1.0.0"
)


# --------------------------------
# HOME ENDPOINT
# --------------------------------

@app.get("/")
def home():

    return {
        "message": "Welcome to House Price Prediction API",
        "status": "Running"
    }


# --------------------------------
# HEALTH CHECK
# --------------------------------

@app.get("/health")
def health_check():

    return {
        "status": "Healthy",
        "model_loaded": True,
        "algorithm": type(model.named_steps["model"]).__name__
    }


# --------------------------------
# HOUSE PRICE PREDICTION
# --------------------------------

@app.post("/predict")
def predict_house_price(house: HouseInput):

    try:

        # Convert user input into dictionary
        user_input = house.model_dump()

        # Prepare all 89 expected features
        input_df = prepare_house_data(
            user_input,
            expected_features
        )

        # Generate prediction
        prediction = model.predict(input_df)[0]

        # Return result
        return {
            "success": True,
            "predicted_house_price": round(float(prediction), 2),
            "currency": "USD",
            "algorithm": "XGBoost"
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )