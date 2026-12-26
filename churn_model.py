"""Logistic regression baseline for bank customer churn.

Run from the project folder:  python churn_model.py
Requires: pandas, numpy, scikit-learn
"""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import RepeatedStratifiedKFold, StratifiedKFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = [
    "ispremium",
    "totalrevenue",
    "engagementscore",
    "balancedtrendscore",
    "monthlytransactions",
]

data = pd.read_csv("Customer_Profitability_tier.csv")
X = data[FEATURES].astype(float)
y = data["churned"].astype(int)

model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))

# Out-of-sample test: 5 folds, repeated 100 times to show how much results vary
splits = RepeatedStratifiedKFold(n_splits=5, n_repeats=100, random_state=42)
scores = []
for train, test in splits.split(X, y):
    model.fit(X.iloc[train], y.iloc[train])
    scores.append(roc_auc_score(y.iloc[test], model.predict_proba(X.iloc[test])[:, 1]))

auc = np.array(scores).reshape(100, 5).mean(axis=1)
print(f"Cross-validated ROC AUC: {auc.mean():.2f} "
      f"(95% of repeats: {np.percentile(auc, 2.5):.2f} to {np.percentile(auc, 97.5):.2f})")
print("A score of 0.50 is no better than guessing.")

# Each customer is scored by a model that did not see them during training
folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
data["churn_score"] = cross_val_predict(model, X, y, cv=folds, method="predict_proba")[:, 1]

top = data.nlargest(20, "churn_score")
print(f"Churned among the 20 highest scores: {top['churned'].sum()} of 20")
print(f"Churn rate across all customers: {y.mean():.0%}")

model.fit(X, y)
weights = pd.Series(model[-1].coef_[0], index=FEATURES).sort_values()
print("\nStandardised coefficients:")
print(weights.round(2).to_string())

data[["customerid", "churned", "churn_score"]].to_csv(
    "churn_scores.csv", index=False, float_format="%.3f"
)
