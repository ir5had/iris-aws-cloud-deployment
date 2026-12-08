from pathlib import Path
import json

import joblib
import numpy as np

from fastapi import FastAPI
from pydantic import BaseModel, Field


# Project paths
BASE_DIR = Path(__file__).resolve().parent
ARTIFACT_DIR = BASE_DIR / "artifacts"

MODEL_PATH = ARTIFACT_DIR / "iris_model.joblib"
METADATA_PATH = ARTIFACT_DIR / "metadata.json"


# Load model and metadata once when the application starts
model = joblib.load(MODEL_PATH)

with open(METADATA_PATH, "r") as file:
    metadata = json.load(file)


class PredictionInput(BaseModel):
    features: list[float] = Field(
        min_length=4,
        max_length=4
    )


app = FastAPI(
    title="Iris Classification API",
    description="Predicts Iris flower species using a trained ML model",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Iris Classification API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model": metadata["model_name"]
    }


@app.post("/predict")
def predict(data: PredictionInput):

    # Convert input features into a NumPy array
    input_data = np.array(
        data.features
    ).reshape(1, -1)

    # Generate prediction
    prediction = model.predict(input_data)

    # Convert numeric class into flower name
    predicted_class = int(prediction[0])

    predicted_flower = metadata["class_mapping"][
        str(predicted_class)
    ]

    return {
        "predicted_class": predicted_class,
        "predicted_flower": predicted_flower
    }
