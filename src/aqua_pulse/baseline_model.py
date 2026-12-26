
from pathlib import Path
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

ROOT = Path(__file__).resolve().parents[2]

train_path = ROOT / "data" / "processed" / "aquapulse_train.csv"
test_path = ROOT / "data" / "processed" / "aquapulse_test.csv"

train_df = pd.read_csv(train_path)
test_df = pd.read_csv(test_path)

TARGET = "next_shortage_status"

X_train = train_df.drop(columns=[TARGET, "date"])
y_train = train_df[TARGET]

X_test = test_df.drop(columns=[TARGET, "date"])
y_test = test_df[TARGET]

# Majority-class baseline
baseline = DummyClassifier(strategy="most_frequent")
baseline.fit(X_train, y_train)

y_pred = baseline.predict(X_test)

print("=" * 60)
print("AQUAPULSE AI - BASELINE MODEL")
print("=" * 60)

print("\nTRAINING TARGET DISTRIBUTION:")
print(y_train.value_counts())

print("\nTESTING TARGET DISTRIBUTION:")
print(y_test.value_counts())

print("\nBASELINE MODEL PERFORMANCE:")
print("Accuracy :", round(accuracy_score(y_test, y_pred), 4))
print("Precision:", round(precision_score(
    y_test, y_pred, pos_label="Shortage", zero_division=0
), 4))
print("Recall   :", round(recall_score(
    y_test, y_pred, pos_label="Shortage", zero_division=0
), 4))
print("F1 Score :", round(f1_score(
    y_test, y_pred, pos_label="Shortage", zero_division=0
), 4))

print("\nCONFUSION MATRIX:")
print(confusion_matrix(y_test, y_pred, labels=["Sufficient", "Shortage"]))

print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, y_pred, zero_division=0))

print("\nBASELINE MODEL COMPLETED")
