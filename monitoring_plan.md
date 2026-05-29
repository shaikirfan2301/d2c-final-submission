# Monitoring Plan

## Data Drift
Monitor feature distributions such as:
- recency_days
- frequency_180d
- monetary_180d

Compare production data with training data monthly.

## Prediction Distribution
Track:
- percentage of churn predictions
- average churn probability

Investigate sudden changes.

## Business Outcomes
Monitor:
- actual customer churn rate
- retention campaign success rate

Compare model predictions with actual outcomes.

## API Errors
Track:
- 4xx errors
- 5xx errors
- response latency

Set alerts for unusual error spikes.

## Retraining Triggers
Retrain model when:
- prediction performance drops
- significant data drift occurs
- business metrics deteriorate

Review model quarterly.