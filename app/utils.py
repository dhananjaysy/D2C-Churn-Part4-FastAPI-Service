import pandas as pd


def risk_level(prob):

    if prob >= 0.70:
        return "high"

    elif prob >= 0.40:
        return "medium"

    return "low"


def risk_explanation(prob):

    if prob >= 0.70:
        return (
            "Customer shows strong churn indicators and should be prioritised for retention."
        )

    elif prob >= 0.40:
        return (
            "Customer shows moderate churn risk and may benefit from engagement campaigns."
        )

    return (
        "Customer currently shows relatively low churn risk."
    )