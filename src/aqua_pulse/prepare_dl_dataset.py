
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "processed"

train_df = pd.read_csv(DATA_DIR / "aquapulse_train.csv")
test_df = pd.read_csv(DATA_DIR / "aquapulse_test.csv")

TARGET = "next_shortage_status"

# Separate features and target
X_train = train_df.drop(columns=[TARGET, "date"])
y_train = train_df[TARGET]

X_test = test_df.drop(columns=[TARGET, "date"])
y_test = test_df[TARGET]

# Convert target labels into binary values
y_train = y_train.map({
    "Sufficient": 0,
    "Shortage": 1
})

y_test = y_test.map({
    "Sufficient": 0,
    "Shortage": 1
})

# Save datasets
X_train.to_csv(DATA_DIR / "dl_X_train.csv", index=False)
X_test.to_csv(DATA_DIR / "dl_X_test.csv", index=False)

y_train.to_csv(DATA_DIR / "dl_y_train.csv", index=False)
y_test.to_csv(DATA_DIR / "dl_y_test.csv", index=False)

print("=" * 60)
print("AQUAPULSE AI - DEEP LEARNING DATA PREPARATION")
print("=" * 60)

print("\nTRAINING FEATURES:", X_train.shape)
print("TESTING FEATURES :", X_test.shape)

print("\nTRAINING TARGET DISTRIBUTION:")
print(y_train.value_counts())

print("\nTESTING TARGET DISTRIBUTION:")
print(y_test.value_counts())

print("\nMISSING VALUES:")
print("Training:", X_train.isnull().sum().sum())
print("Testing :", X_test.isnull().sum().sum())

print("\nTARGET VALIDATION:")
print("Training target valid:", y_train.isin([0, 1]).all())
print("Testing target valid :", y_test.isin([0, 1]).all())

print("\nDATASETS SAVED SUCCESSFULLY")
