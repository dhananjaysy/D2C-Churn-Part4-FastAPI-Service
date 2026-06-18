from fastapi import FastAPI
from app.schemas import CustomerFeatures, BatchRequest
from app.utils import risk_level, risk_explanation
import pandas as pd
import joblib

artifact = joblib.load(
    "model.pkl"
)
model = artifact["model"]
encoders = artifact["encoders"]
feature_cols = artifact["feature_cols"]
threshold = artifact["threshold"]

app = FastAPI(
    title="Customer Churn Prediction API "
)

@app.get("/health",
         tags = ["Health Check"],
         summary = "Check API Status"
         )
def health():

    return {
        "status": "ok"
    }

def prepare_features(df):

    categorical = [
        "city_tier",
        "age_group",
        "acquisition_channel",
        "loyalty_tier",
        "preferred_category",
        "marketing_consent"
    ]

    for col in categorical:

        df[f"{col}_enc"] = encoders[col].transform(
            df[col]
        )

    return df[feature_cols]

@app.post("/predict",
          tags = ["Predictions"],
          summary = "Predict Customer Churn"
          )
def predict(customer: CustomerFeatures):

    df = pd.DataFrame(
        [customer.dict()]
    )

    X = prepare_features(df)

    probability = (
        model.predict_proba(X)[0][1]
    )

    prediction = int(
        probability >= threshold
    )

    return {

        "churn_probability":
            round(float(probability),4),

        "predicted_class":
            prediction,

        "risk_level":
            risk_level(probability),

        "risk_explanation":
            risk_explanation(probability)
    }

from typing import List
@app.post("/batch_predict",
          tags = ["Predictions"],
          summary = "Batch Churn Prediction"
          )
def batch_predict(
    request: BatchRequest
):

    df = pd.DataFrame(
        [c.dict() for c in request.customers]
    )

    X = prepare_features(df)

    probs = (
        model.predict_proba(X)
        [:,1]
    )

    output = []

    for prob in probs:

        output.append({

            "churn_probability":
                round(float(prob),4),

            "predicted_class":
                int(prob >= threshold),

            "risk_level":
                risk_level(prob)
        })

    return output