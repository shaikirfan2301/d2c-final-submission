# FastAPI Churn Scoring Service

## Project Overview

This project provides a FastAPI service for customer churn prediction.

Endpoints:
- GET /health
- POST /predict
- POST /batch_predict

The API loads a trained churn model from model.pkl and returns churn probability, predicted class, risk level, and explanation.

---

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Run API:

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### GET /health

Response:

```json
{
  "status": "ok"
}
```

### POST /predict

Sample Request:

```json
{
  "city_tier": "Tier1",
  "age_group": "25-34",
  "acquisition_channel": "Organic",
  "loyalty_tier": "Gold",
  "preferred_category": "Electronics",
  "marketing_consent": "Yes",
  "recency_days": 20,
  "frequency_180d": 5,
  "monetary_180d": 5000,
  "return_rate_180d": 0.1,
  "avg_discount_pct_180d": 15,
  "avg_rating_180d": 4.2,
  "category_diversity_180d": 3,
  "ticket_count_90d": 2,
  "negative_ticket_rate_90d": 0.0,
  "avg_resolution_hours_90d": 24,
  "days_since_signup": 400,
  "sessions_30d": 12,
  "product_views_30d": 50,
  "cart_adds_30d": 5,
  "wishlist_adds_30d": 2,
  "abandoned_carts_30d": 1,
  "email_opens_30d": 8,
  "campaign_clicks_30d": 3,
  "last_visit_days_ago": 5
}
```

Sample Response:

```json
{
  "churn_probability": 0.72,
  "predicted_class": 1,
  "risk_level": "high",
  "risk_explanation": "High churn risk due to low engagement and customer activity."
}
```

### POST /batch_predict

Accepts a list of customer records and returns predictions for each customer.

---

## Running Tests

```bash
pytest
```

---

## Model Notes

The model was trained using the churn dataset provided in Part 3 and exported as model.pkl.

---

## Responsible Use

This API supports retention efforts and customer engagement strategies.

Predictions should not be used as the sole basis for business decisions and should always be reviewed by human stakeholders.

## Responsible Use

This API provides churn-risk predictions to support retention efforts.

The output should:
- help prioritize customer outreach
- support marketing and retention strategies

The output should not:
- be the sole basis for business decisions
- be used to discriminate against customers
- replace human review and judgment

Predictions are probabilistic estimates and may be incorrect.