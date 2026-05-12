from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pickle
import os


# Define input schema 
class InputData(BaseModel):
    MedInc: float
    AveRooms: float
    AveOccup: float
    HouseAge: float

# Initialize FastAPI app
app = FastAPI(title="California Housing Price Prediction API")

# Load trained model
lr_path = os.path.join('model', 'linear_regression_model.pkl')
gb_path = os.path.join('model', 'gradient_boosting_model.pkl') 
models = {} 

with open(lr_path, 'rb') as f:
    models['Linear Regression'] = pickle.load(f)

with open(gb_path, 'rb') as f:
    models['Gradient Boosting'] = pickle.load(f)

@app.get("/")
def read_root():
    return {"message": "Welcome to the California Housing Price Prediction API! Use the /predict endpoint to get house price predictions."}


# Define prediction endpoint
@app.post("/predict")
def predict(data: InputData, model: str):

    if model not in models:
        raise HTTPException(status_code=400, detail=f"Model '{model}' not found. Available models: {list(models.keys())}")
    
    model = models[model]

    # If any feature is missing, return an error
    if not all([data.MedInc, data.AveRooms, data.AveOccup, data.HouseAge]):
        raise HTTPException(status_code=400, detail="All features (MedInc, AveRooms, AveOccup, HouseAge) are required.")
    
    # Check negative
    if data.MedInc < 0 or data.AveRooms < 0 or data.AveOccup < 0 or data.HouseAge < 0:
        raise HTTPException(status_code=400, detail="All features must be non-negative.")

    # Convert input data to a format suitable for the model
    input_features = [[data.MedInc, data.AveRooms, data.AveOccup, data.HouseAge]]
    
    # Make prediction
    prediction = model.predict(input_features)
    
    return {"predicted_house_price": float(prediction[0])}