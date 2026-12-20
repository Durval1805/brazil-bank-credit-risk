"""
helpers.py - small tools shared by several notebooks
(course rule 4.9: code used in more than one place lives in one file and is imported).

Attribution: drafted with Claude (Anthropic); adapted and commented by me.
"""


from pathlib import Path

import numpy as np
import pandas as pd

#Project folders
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT/"data"/"raw"
PROCESSED = ROOT/"data"/"processed"
FIGURES = ROOT / "figures"
RESULTS = ROOT / "results"

#What the models predict (the two targets)
TARGET = "y_next"       # high-risk share next quarter
TARGET_CHANGE = "y_change"      # change in the high-risk share (second target)
FEATURES = ["high_risk_share", "loan_growth", "capital_ratio", "liquidity_ratio",
            "log_assets","funding_ratio", "loans_to_assets", "roa"]


def load_clean_data():
    return pd.read_csv(PROCESSED / "bank_quarters.csv", dtype={"bank_id":str})


#Mean absolute error: average size of the errors.
def mae(y_true, y_pred):
    return float((y_true - y_pred).abs().mean())


#Root mean squared error: typical size of the errors, where big misses count more.
def rmse(y_true, y_pred):
    return float(((y_true-y_pred)**2).mean() ** 0.5)


#RMSE and MAE in percentage points for each model
def score_table(predictions):
    rows = []
    for (model, year), group in predictions.groupby(["model", "year"]):
        rows.append({"model": model, "test year": str(year),
                     "RMSE": rmse(group["y_true"], group["y_pred"]) * 100,
                     "MAE": mae(group["y_true"], group["y_pred"]) * 100})
    for model, group in predictions.groupby("model"):
        rows.append({"model": model, "test year": "all",
                     "RMSE": rmse(group["y_true"], group["y_pred"]) * 100,
                     "MAE": mae(group["y_true"], group["y_pred"]) * 100})
    table = pd.DataFrame(rows).pivot(index="model", columns="test year", values=["RMSE", "MAE"])
    return table.round(3)