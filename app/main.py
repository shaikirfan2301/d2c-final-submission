from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import pickle
import pandas as pd

app = FastAPI(title="Churn Prediction API")

# Load model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

# Input schema
class CustomerData(BaseModel):
    city_tier: str
    age_group: str
    acquisition_channel: str
    loyalty_tier: str
    preferred_category: str
    marketing_consent: str

    recency_days: int
    frequency_180d: int
    monetary_180d: float
    return_rate_180d: float
    avg_discount_pct_180d: float
    avg_rating_180d: float
    category_diversity_180d: int

    ticket_count_90d: int
    negative_ticket_rate_90d: float
    avg_resolution_hours_90d: float

    days_since_signup: int

    sessions_30d: int
    product_views_30d: int
    cart_adds_30d: int
    wishlist_adds_30d: int
    abandoned_carts_30d: int
    email_opens_30d: int
    campaign_clicks_30d: int
    last_visit_days_ago: int


# Health endpoint
@app.get("/health")
def health():
    return {"status": "ok"}


# Risk explanation helper
def generate_explanation(probability):
    if probability > 0.7:
        return "High churn risk due to low engagement and customer activity."
    elif probability > 0.4:
        return "Moderate churn risk. Customer activity is average."
    else:
        return "Low churn risk. Customer engagement is healthy."


# Single prediction endpoint
@app.post("/predict")
def predict(data: CustomerData):

    input_df = pd.DataFrame([data.dict()])

    probability = float(model.predict_proba(input_df)[0][1])

    prediction = int(probability >= 0.5)

    if probability > 0.7:
        risk_level = "high"
    elif probability > 0.4:
        risk_level = "medium"
    else:
        risk_level = "low"

    return {
        "churn_probability": round(probability, 4),
        "predicted_class": prediction,
        "risk_level": risk_level,
        "risk_explanation": generate_explanation(probability)
    }


# Batch prediction endpoint
@app.post("/batch_predict")
def batch_predict(customers: List[CustomerData]):

    input_df = pd.DataFrame([customer.dict() for customer in customers])

    probabilities = model.predict_proba(input_df)[:, 1]

    results = []

    for prob in probabilities:

        prediction = int(prob >= 0.5)

        if prob > 0.7:
            risk_level = "high"
        elif prob > 0.4:
            risk_level = "medium"
        else:
            risk_level = "low"

        results.append({
            "churn_probability": round(float(prob), 4),
            "predicted_class": prediction,
            "risk_level": risk_level,
            "risk_explanation": generate_explanation(prob)
        })

    return {"predictions": results}