import sys 
import os
sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), " . . ")
    )
)
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():

    response = client.get("/health")

    assert response.status_code == 200


def test_predict():

    payload = {

        "customer_id": "CUST00001",
        "recency_days": 45.0,
        "frequency_180d": 3.0,
        "monetary_180d": 2500.0,
        "return_rate_180d": 0.1,
        "avg_discount_pct_180d": 0.15,
        "avg_rating_180d": 3.8,
        "category_diversity_180d": 2.0,
        "ticket_count_90d": 1.0,
        "negative_ticket_rate_90d": 0.0,
        "avg_resolution_hours_90d": 12.0,
        "days_since_signup": 365.0,
        "sessions_30d": 5.0,
        "product_views_30d": 12.0,
        "cart_adds_30d": 2.0,
        "wishlist_adds_30d": 1.0,
        "abandoned_carts_30d": 1.0,
        "email_opens_30d": 3.0,
        "campaign_clicks_30d": 1.0,
        "last_visit_days_ago": 7.0,
        "city_tier": "Tier 1",
        "age_group": "25-34",
        "acquisition_channel": "Organic",
        "loyalty_tier": "Silver",
        "preferred_category": "Skin Care",
        "marketing_consent": "Yes",
    }

    response = client.post(
        "/predict",
        json=payload
    )

    assert response.status_code == 200


def test_batch_predict():

    payload = [
        {
                "customer_id": "CUST00001",
                "recency_days": 45.0,
                "frequency_180d": 3.0,
                "monetary_180d": 2500.0,
                "return_rate_180d": 0.1,
                "avg_discount_pct_180d": 0.15,
                "avg_rating_180d": 3.8,
                "category_diversity_180d": 2.0,
                "ticket_count_90d": 1.0,
                "negative_ticket_rate_90d": 0.0,
                "avg_resolution_hours_90d": 12.0,
                "days_since_signup": 365.0,
                "sessions_30d": 5.0,
                "product_views_30d": 12.0,
                "cart_adds_30d": 2.0,
                "wishlist_adds_30d": 1.0,
                "abandoned_carts_30d": 1.0,
                "email_opens_30d": 3.0,
                "campaign_clicks_30d": 1.0,
                "last_visit_days_ago": 7.0,
                "city_tier": "Tier 1",
                "age_group": "25-34",
                "acquisition_channel": "Organic",
                "loyalty_tier": "Silver",
                "preferred_category": "Skin Care",
                "marketing_consent": "Yes",
        }
    ]

    response = client.post(
        "/batch_predict",
        json=payload
    )

    assert response.status_code == 200