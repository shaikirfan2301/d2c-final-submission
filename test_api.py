from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_predict():
    sample = {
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

    response = client.post("/predict", json=sample)

    assert response.status_code == 200

    data = response.json()

    assert "churn_probability" in data
    assert "predicted_class" in data
    assert "risk_level" in data
    assert "risk_explanation" in data


def test_batch_predict():
    sample = [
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
    ]

    response = client.post("/batch_predict", json=sample)

    assert response.status_code == 200

    data = response.json()

    assert "predictions" in data
    assert len(data["predictions"]) > 0