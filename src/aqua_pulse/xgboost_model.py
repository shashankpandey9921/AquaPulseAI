
from pathlib import Path
import pandas as pd
import joblib

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, confusion_matrix, classification_report
)
from xgboost import XGBClassifier

ROOT = Path(__file__).resolve().parents[2]

train_df = pd.read_csv(ROOT / "data/processed/aquapulse_train.csv")
test_df = pd.read_csv(ROOT / "data/processed/aquapulse_test.csv")

TARGET = "next_shortage_status"

X_train = train_df.drop(columns=[TARGET, "date"])
y_train = train_df[TARGET]

X_test = test_df.drop(columns=[TARGET, "date"])
y_test = test_df[TARGET]

numeric_features = X_train.select_dtypes(include="number").columns.tolist()
categorical_features = X_train.select_dtypes(exclude="number").columns.tolist()

numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median"))
])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer([
    ("numeric", numeric_pipeline, numeric_features),
    ("categorical", categorical_pipeline, categorical_features)
])

y_train_encoded = (y_train == "Shortage").astype(int)

model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", XGBClassifier(
        n_estimators=300,
        max_depth=5,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        objective="binary:logistic",
        eval_metric="logloss",
        random_state=42,
        n_jobs=-1
    ))
])

model.fit(X_train, y_train_encoded)

predictions = model.predict(X_test)
y_pred = pd.Series(predictions).map({
    1: "Shortage",
    0: "Sufficient"
})

print("=" * 60)
print("AQUAPULSE AI - XGBOOST")
print("=" * 60)

print("\nMODEL PERFORMANCE:")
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

# Save trained model
MODEL_DIR = ROOT / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

model_path = MODEL_DIR / "xgboost_model.joblib"
joblib.dump(model, model_path)

print("\nModel saved:", model_path)
print("\nXGBOOST COMPLETED")

