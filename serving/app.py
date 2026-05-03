from fastapi import FastAPI
import joblib
import numpy as np
from pydantic import BaseModel

app = FastAPI()

# Load model
model = joblib.load("models/model.pkl")


# Request schema
class StudentInput(BaseModel):
    attendance_pct: float
    quiz_avg: float
    assign_avg: float
    study_hours: float
    midterm_score: float


@app.get("/")
def home():
    return {"message": "Student Performance Prediction API is running"}


@app.post("/predict")
def predict(data: StudentInput):

    input_data = np.array([
        [
            data.attendance_pct,
            data.quiz_avg,
            data.assign_avg,
            data.study_hours,
            data.midterm_score
        ]
    ])

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    return {
        "prediction": int(prediction),
        "risk_probability": float(probability)
    }