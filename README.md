# Part 4: FastAPI Churn Prediction Service

## Project Overview

This project implements a FastAPI-based churn prediction service for a D2C business. The API loads a trained machine learning model and provides churn-risk predictions for individual customers or batches of customers.

---

## Repository Structure

```text
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   └── utils.py
├── tests/
│   └── test_api.py
├── model.pkl
├── monitoring_plan.md
├── requirements.txt
├── pytest.ini
└── README.md
```

---

## Setup Instructions

### Clone the Repository

```bash
git clone <repository-url>
cd Part4_FastAPI_Service
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

```bash
./venv/Scripts/Activate   #Windows
source venv/bin/activate  #Mac/Linux
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the API

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Test Execution

Run all API tests:

```bash
pytest -v
```

---

## Endpoint Details

### GET /health

Returns a simple health check response indicating that the API is running.

#### Sample Response

```json
{
  "status": "ok"
}
```

---

### POST /predict

Accepts a single customer record and returns churn prediction results.

#### Sample Request

```json
{
  "customer_id": "CUST00001",
  "recency_days": 30,
  "frequency_180d": 4,
  "monetary_180d": 2500,
  "return_rate_180d": 0.1,
  "avg_discount_pct_180d": 0.2,
  "avg_rating_180d": 4.2,
  "category_diversity_180d": 3,
  "ticket_count_90d": 1,
  "negative_ticket_rate_90d": 0.1,
  "avg_resolution_hours_90d": 12,
  "days_since_signup": 300,
  "sessions_30d": 10,
  "product_views_30d": 15,
  "cart_adds_30d": 4,
  "wishlist_adds_30d": 2,
  "abandoned_carts_30d": 1,
  "email_opens_30d": 5,
  "campaign_clicks_30d": 1,
  "last_visit_days_ago": 3,
  "city_tier": "Tier 1",
  "age_group": "25-34",
  "acquisition_channel": "Organic",
  "loyalty_tier": "Silver",
  "preferred_category": "Skin Care",
  "marketing_consent": "Yes"
}
```

#### Sample Response

```json
{
  "churn_probability": 0.0829,
  "predicted_class": 0,
  "risk_level": "low",
  "risk_explanation": "Customer currently shows relatively low churn risk."
}
```

---

### POST /batch_predict

Accepts multiple customer records and returns predictions for each customer.

**Sample request:**
```json
{
  "customers": [
    { ...customer_1_features... },
    { ...customer_2_features... }
  ]
}
```

#### Sample Response

```json
[
  {
    "churn_probability": 0.0911,
    "predicted_class": 0,
    "risk_level": "low"
  },
  {
    "churn_probability": 0.3176,
    "predicted_class": 0,
    "risk_level": "low"
  }
]
```

---

## Input Validation

Pydantic models are used for request validation.

Validation includes:

* Required field validation
* Data type validation
* Non-negative numeric values
* Controlled categorical values

---


## Model and Source Data Notes

* `model.pkl` contains the trained Logistic Regression , label encoders for all categorical features, the list of 25 feature columns, and the decision threshold (0.39)
* The model was trained on `rfm_modeling_snapshot.csv` using data up to 2025-09-30
* Do not use predictions for customers with fewer than 30 days of account history

