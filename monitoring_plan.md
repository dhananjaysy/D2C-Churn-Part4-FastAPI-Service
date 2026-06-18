# Monitoring Plan and Responsible Use


## 1. Data Drift

The distribution of incoming customer data should be compared with the data used during model training.

Examples:

* Average recency_days
* Average frequency_180d
* Average monetary_180d
* Return rate patterns

Large changes may indicate that customer behaviour has shifted and model performance could degrade.

## 2. Prediction Distribution

Customers predicted as high-risk should be tracked over time.

Monitor:

* Is the churn probability distribution changing significantly?
* Is the model suddenly predicting too many or too few churners?
* Are risk levels remaining stable?

Unexpected shifts should be investigated.

## 3. Business Outcomes

Predictions should be compared with actual customer behaviour.

Track:

* Actual churn rate
* Precision
* Recall
* Retention campaign success rate

This helps determine whether the model continues to provide business value.

## 4. API Reliability

The service should be monitored for operational issues.

Track:

* Request volume
* Response time
* Failed requests
* Validation errors
* Server downtime

## 5. Retraining Triggers

The model should be reviewed and retrained when:

* Performance drops noticeably.
* Data drift becomes significant.
* New customer behaviour patterns emerge.
* Business teams report poor prediction quality.


---

# Responsible Use

Recommended use:

* Prioritising retention outreach.
* Identifying customers who may require additional attention.
* Supporting marketing and customer-success teams.

Not recommended:

* Automatically denying benefits or services.
* Making decisions without human review.
* Using predictions as the only indicator of customer value.
