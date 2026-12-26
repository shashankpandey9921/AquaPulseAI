
from pathlib import Path
import numpy as np
import pandas as pd
import joblib

from sklearn.metrics import (
    roc_auc_score,
    balanced_accuracy_score,
    confusion_matrix,
    classification_report
)

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "processed"
MODEL_DIR = ROOT / "models"

X_test = np.load(DATA_DIR / "dl_X_test_processed.npy")
y_test = pd.read_csv(DATA_DIR / "dl_y_test.csv").iloc[:, 0]

model = joblib.load(MODEL_DIR / "ann_model.joblib")

y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

roc_auc = roc_auc_score(y_test, y_prob)
balanced_acc = balanced_accuracy_score(y_test, y_pred)

print("=" * 60)
print("AQUAPULSE AI - ANN EVALUATION")
print("=" * 60)

print("\nROC-AUC:", round(roc_auc, 4))
print("Balanced Accuracy:", round(balanced_acc, 4))

print("\nCONFUSION MATRIX:")
print(confusion_matrix(y_test, y_pred))

print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, y_pred, zero_division=0))

print("\nANN EVALUATION COMPLETED")

