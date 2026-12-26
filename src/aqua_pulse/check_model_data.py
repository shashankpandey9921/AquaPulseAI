
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[2]

train = pd.read_csv(ROOT / "data/processed/aquapulse_train.csv")
test = pd.read_csv(ROOT / "data/processed/aquapulse_test.csv")

TARGET = "next_shortage_status"

print("=" * 65)
print("AQUAPULSE AI - MODEL DATA DIAGNOSTICS")
print("=" * 65)

# 1. Dataset shapes
print("\n1. DATASET SHAPES")
print("Training:", train.shape)
print("Testing :", test.shape)

# 2. Target distribution
print("\n2. TARGET DISTRIBUTION")

for name, df in [("TRAINING", train), ("TESTING", test)]:
    print(f"\n{name}:")
    print(df[TARGET].value_counts())
    print("\nPercentages:")
    print((df[TARGET].value_counts(normalize=True) * 100).round(2))

# 3. Missing values
print("\n3. MISSING VALUES")
print("Training missing:", train.isnull().sum().sum())
print("Testing missing :", test.isnull().sum().sum())

# 4. Infinite values
print("\n4. INFINITE VALUES")

for name, df in [("TRAINING", train), ("TESTING", test)]:
    numeric = df.select_dtypes(include=np.number)
    print(name, ":", np.isinf(numeric).sum().sum())

# 5. Date distribution
print("\n5. DATE DISTRIBUTION")
for name, df in [("TRAINING", train), ("TESTING", test)]:
    dates = pd.to_datetime(df["date"])
    print(f"\n{name}")
    print("Start:", dates.min())
    print("End  :", dates.max())
    print("Unique dates:", dates.nunique())

# 6. Feature distribution comparison
print("\n6. NUMERIC FEATURE DISTRIBUTION COMPARISON")

numeric_features = train.select_dtypes(include=np.number).columns.tolist()
numeric_features.remove(TARGET) if TARGET in numeric_features else None

comparison = []

for feature in numeric_features:
    train_mean = train[feature].mean()
    test_mean = test[feature].mean()

    train_std = train[feature].std()
    test_std = test[feature].std()

    comparison.append({
        "Feature": feature,
        "Train Mean": train_mean,
        "Test Mean": test_mean,
        "Train Std": train_std,
        "Test Std": test_std
    })

comparison_df = pd.DataFrame(comparison)

print(comparison_df.round(3).to_string(index=False))

# 7. Target relationship with numeric features
print("\n7. NUMERIC FEATURE CORRELATION WITH TARGET")

combined = pd.concat([train, test], ignore_index=True)
combined["target_binary"] = (
    combined[TARGET] == "Shortage"
).astype(int)

correlations = (
    combined[numeric_features + ["target_binary"]]
    .corr(numeric_only=True)["target_binary"]
    .drop("target_binary")
    .sort_values(key=abs, ascending=False)
)

print(correlations.round(4).to_string())

# 8. Check duplicate records
print("\n8. DUPLICATE RECORDS")
print("Training duplicates:", train.duplicated().sum())
print("Testing duplicates :", test.duplicated().sum())

# 9. Target validation
print("\n9. TARGET VALIDATION")
print("Training target missing:", train[TARGET].isnull().sum())
print("Testing target missing :", test[TARGET].isnull().sum())

print("\n10. DIAGNOSTIC COMPLETED")
