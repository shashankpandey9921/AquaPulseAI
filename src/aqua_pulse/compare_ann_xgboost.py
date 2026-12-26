
from pathlib import Path
import numpy as np
import pandas as pd
import joblib

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    balanced_accuracy_score,
    roc_auc_score
)

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "processed"
MODEL_DIR = ROOT / "models"

y_test = pd.read_csv(DATA_DIR / "dl_y_test.csv").iloc[:, 0]

# Load ANN
X_test_ann = np.load(DATA_DIR / "dl_X_test_processed.npy")
ann = joblib.load(MODEL_DIR / "ann_model.joblib")

ann_pred = ann.predict(X_test_ann)
ann_prob = ann.predict_proba(X_test_ann)[:, 1]

# Load XGBoost
test_df = pd.read_csv(DATA_DIR / "aquapulse_test.csv")
X_test_xgb = test_df.drop(columns=["next_shortage_status", "date"])

xgb = joblib.load(MODEL_DIR / "best_model.joblib")

xgb_pred = xgb.predict(X_test_xgb)
xgb_prob = xgb.predict_proba(X_test_xgb)[:, 1]

# Convert XGBoost predictions to binary if needed
xgb_pred = np.asarray(xgb_pred).astype(int)

models = {
    "ANN": (ann_pred, ann_prob),
    "XGBoost": (xgb_pred, xgb_prob)
}

results = []

for name, (pred, prob) in models.items():

    results.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, pred),
        "Balanced Accuracy": balanced_accuracy_score(y_test, pred),
        "Precision": precision_score(y_test, pred, zero_division=0),
        "Recall": recall_score(y_test, pred, zero_division=0),
        "F1 Score": f1_score(y_test, pred, zero_division=0),
        "ROC-AUC": roc_auc_score(y_test, prob)
    })

results_df = pd.DataFrame(results)

print("=" * 65)
print("AQUAPULSE AI - ANN VS XGBOOST COMPARISON")
print("=" * 65)

print(results_df.round(4).to_string(index=False))

output_path = DATA_DIR / "ann_xgboost_comparison.csv"
results_df.to_csv(output_path, index=False)

print("\nComparison saved:", output_path)
