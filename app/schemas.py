from pydantic import BaseModel, Field, validator
from typing import Literal, List, Optional

class CustomerFeatures(BaseModel):
    customer_id: str = Field(..., example="CUST00001")

    recency_days: float = Field(..., ge=0, example=45.0)
    frequency_180d: float = Field(..., ge=0, example=3.0)
    monetary_180d: float = Field(..., ge=0, example=2500.0)

    return_rate_180d: float = Field(..., ge=0, le=1, example=0.1)
    avg_discount_pct_180d: float = Field(..., ge=0, le=1, example=0.15)
    avg_rating_180d: float = Field(..., ge=1, le=5, example=3.8)
    category_diversity_180d: float = Field(..., ge=0, example=2.0)

    ticket_count_90d: float = Field(..., ge=0, example=1.0)
    negative_ticket_rate_90d: float = Field(..., ge=0, le=1, example=0.0)
    avg_resolution_hours_90d: float = Field(..., ge=0, example=12.0)

    days_since_signup: float = Field(..., ge=0, example=365.0)

    sessions_30d: float = Field(..., ge=0, example=5.0)
    product_views_30d: float = Field(..., ge=0, example=12.0)
    cart_adds_30d: float = Field(..., ge=0, example=2.0)
    wishlist_adds_30d: float = Field(..., ge=0, example=1.0)
    abandoned_carts_30d: float = Field(..., ge=0, example=1.0)
    email_opens_30d: float = Field(..., ge=0, example=3.0)
    campaign_clicks_30d: float = Field(..., ge=0, example=1.0)
    last_visit_days_ago: float = Field(..., ge=0, example=7.0)

    city_tier: Literal["Tier 1", "Tier 2", "Tier 3"] = Field(..., example="Tier 1")
    age_group: Literal["18-24", "25-34", "35-44", "45+"] = Field(..., example="25-34")
    acquisition_channel: Literal[
        "Google Search", "Influencer", "Instagram",
        "Marketplace", "Organic", "Referral"
    ] = Field(..., example="Organic")
    loyalty_tier: Literal["Gold", "Non-enrolled", "Platinum", "Silver"] = Field(
        ..., example="Silver"
    )
    preferred_category: Literal[
        "Baby Care", "Fragrance", "Hair Care", "Makeup", "Skin Care", "Wellness"
    ] = Field(..., example="Skin Care")
    marketing_consent: Literal["Yes", "No"] = Field(..., example="Yes")


class BatchRequest(BaseModel):
    customers: List[CustomerFeatures]