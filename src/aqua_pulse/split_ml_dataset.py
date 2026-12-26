
import pandas as pd
from pathlib import Path

# Load datasets
df = pd.read_csv(
    "data/processed/aquapulse_selected_features.csv"
)

original = pd.read_csv(
    "data/processed/aquapulse_ml_dataset.csv"
)

df["date"] = pd.to_datetime(original["date"])

# Sort chronologically
df = df.sort_values("date").reset_index(drop=True)

# Split using unique dates (80% train, 20% test)
dates = sorted(df["date"].unique())

split_index = int(len(dates) * 0.8)
cutoff_date = dates[split_index - 1]

train_df = df[df["date"] <= cutoff_date].copy()
test_df = df[df["date"] > cutoff_date].copy()

# Save datasets
Path("data/processed").mkdir(
    parents=True, exist_ok=True
)

train_df.to_csv(
    "data/processed/aquapulse_train.csv",
    index=False
)

test_df.to_csv(
    "data/processed/aquapulse_test.csv",
    index=False
)

# Validation
print("=" * 60)
print("AQUAPULSE AI - CHRONOLOGICAL DATA SPLITTING")
print("=" * 60)

print("\nTraining shape:", train_df.shape)
print("Testing shape:", test_df.shape)

print("\nTraining date range:")
print(train_df["date"].min(), "to", train_df["date"].max())

print("\nTesting date range:")
print(test_df["date"].min(), "to", test_df["date"].max())

print("\nTraining percentage:",
      round(len(train_df) / len(df) * 100, 2))

print("Testing percentage:",
      round(len(test_df) / len(df) * 100, 2))

print("\nNo date overlap:",
      train_df["date"].max() < test_df["date"].min())

print("\nTotal records preserved:",
      len(train_df) + len(test_df) == len(df))

print("\nTRAINING AND TESTING SPLIT COMPLETED")
