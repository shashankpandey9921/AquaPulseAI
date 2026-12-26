
from pathlib import Path
import numpy as np
import pandas as pd
import joblib

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "processed"
MODEL_DIR = ROOT / "models"

X_train = pd.read_csv(DATA_DIR / "dl_X_train.csv")
X_test = pd.read_csv(DATA_DIR / "dl_X_test.csv")

numeric_features = X_train.select_dtypes(include="number").columns.tolist()
categorical_features = X_train.select_dtypes(exclude="number").columns.tolist()

numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(
        handle_unknown="ignore",
        sparse_output=False
    ))
])

preprocessor = ColumnTransformer([
    ("numeric", numeric_pipeline, numeric_features),
    ("categorical", categorical_pipeline, categorical_features)
])

X_train_processed = preprocessor.fit_transform(X_train)
X_test_processed = preprocessor.transform(X_test)

MODEL_DIR.mkdir(parents=True, exist_ok=True)

np.save(DATA_DIR / "dl_X_train_processed.npy", X_train_processed)
np.save(DATA_DIR / "dl_X_test_processed.npy", X_test_processed)

joblib.dump(
    preprocessor,
    MODEL_DIR / "dl_preprocessor.joblib"
)

print("=" * 60)
print("AQUAPULSE AI - DEEP LEARNING PREPROCESSING")
print("=" * 60)

print("\nProcessed training shape:", X_train_processed.shape)
print("Processed testing shape :", X_test_processed.shape)

print("\nTraining missing values:", np.isnan(X_train_processed).sum())
print("Testing missing values :", np.isnan(X_test_processed).sum())

print("\nAll training values finite:", np.isfinite(X_train_processed).all())
print("All testing values finite :", np.isfinite(X_test_processed).all())

print("\nPreprocessor saved successfully.")
