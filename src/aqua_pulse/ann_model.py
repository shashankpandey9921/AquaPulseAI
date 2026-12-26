
from pathlib import Path
import numpy as np
import pandas as pd
import joblib

from sklearn.neural_network import MLPClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "processed"
MODEL_DIR = ROOT / "models"

X_train = np.load(DATA_DIR / "dl_X_train_processed.npy")
X_test = np.load(DATA_DIR / "dl_X_test_processed.npy")

y_train = pd.read_csv(DATA_DIR / "dl_y_train.csv").iloc[:, 0]
y_test = pd.read_csv(DATA_DIR / "dl_y_test.csv").iloc[:, 0]

model = MLPClassifier(
    hidden_layer_sizes=(128, 64, 32),
    activation="relu",
    solver="adam",
    alpha=0.001,
    learning_rate_init=0.001,
    max_iter=200,
    early_stopping=True,
    validation_fraction=0.15,
    n_iter_no_change=15,
    random_state=42
)

print("=" * 60)
print("AQUAPULSE AI - ARTIFICIAL NEURAL NETWORK")
print("=" * 60)

print("\nTraining ANN model...")

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("\nTRAINING COMPLETED")
print("Iterations:", model.n_iter_)

print("\nMODEL PERFORMANCE:")
print("Accuracy :", round(accuracy_score(y_test, y_pred), 4))
print("Precision:", round(precision_score(y_test, y_pred, zero_division=0), 4))
print("Recall   :", round(recall_score(y_test, y_pred, zero_division=0), 4))
print("F1 Score :", round(f1_score(y_test, y_pred, zero_division=0), 4))

print("\nCONFUSION MATRIX:")
print(confusion_matrix(y_test, y_pred))

print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, y_pred, zero_division=0))

MODEL_DIR.mkdir(parents=True, exist_ok=True)

joblib.dump(model, MODEL_DIR / "ann_model.joblib")

print("\nANN model saved successfully.")
