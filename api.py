from fastapi import FastAPI
from pydantic import BaseModel, conlist

app=FastAPI()
@app.get("/")
def home():
    return{"message" : "Fraud Detection API running"}
import joblib
model=joblib.load("CC_fraud.pkl")
class FraudInput(BaseModel):
    features: conlist(float, min_length=12, max_length=12) 
@app.post("/predict")
def predict(data: FraudInput):
    prediction = model.predict([data.features])
    return {"fraud_prediction": int(prediction[0])}