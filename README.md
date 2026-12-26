# Customer Churn Analysis Project

This project contains customer data grouped into tiers and analyzed for revenue, engagement, and churn. Below are the main data files included:

## Data Files

| File Name | Description |
|-----------|-------------|
| [Customer_Profitability_tier.csv](./Customer_Profitability_tier.csv) | List of customers with profitability tiers |
| [Summary_of_Profitability_tier_patterns.csv](./Summary%20of%20Profitability_tier%20patterns.csv) | Summary of engagement and transactions by tier |
| [Risk_Profile_based_on_Multi_factor_condition.csv](./Risk_Profile%20based%20on%20Multi_factor_condition.csv) | Risk levels assigned to premium customers |
| [Premium_Customer_Churn_Rate.csv](./Premium_Customer_Churn_Rate.csv) | Rate of churn among premium customers |

## SQL Script

You can find the full SQL logic used in this project [here](./customer_churn_analysis.sql).

## Key Findings
- Premium customers churned at 40% (6 of 15), against 15% of regular customers (13 of 85).
- Premium customers hold 70% of the revenue attached to churned customers.
- Risk flags built without churn status did not predict churn in this sample.
- Recommendation: review the 9 active premium customers and collect exit reasons before relying on a model.

## Predictive Model
`churn_model.py` is a logistic regression baseline built with pandas, NumPy and scikit-learn. Run it with `python churn_model.py`.

- **Validation:** 5-fold cross-validation repeated 100 times, scoring customers held out from training.
- **Baseline result:** ROC AUC 0.63 (0.50 is guessing); permutation test p = 0.08.
- **Next step:** add exit reasons, pre-churn behaviour and more customers, then revalidate before using scores to target individuals.

## Report and Model
- [Two-page summary (PDF)](./Bank_Customer_Churn_Analysis.pdf)
- [Predictive model (Python)](./churn_model.py)
