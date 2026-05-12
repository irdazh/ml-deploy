from fastapi import FastAPI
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
model_path = os.path.join('model', 'linear_regression_model.pkl')
with open(model_path, 'rb') as f:
    model = pickle.load(f)

# Define prediction endpoint
@app.post("/predict")
def predict(data: InputData):
    # Convert input data to a format suitable for the model
    input_features = [[data.MedInc, data.AveRooms, data.AveOccup, data.HouseAge]]
    
    # Make prediction
    prediction = model.predict(input_features)
    
    return {"predicted_house_price": float(prediction[0])}