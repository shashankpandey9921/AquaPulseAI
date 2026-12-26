
import pandas as pd
import numpy as np
from pathlib import Path

print("=" * 65)
print("AQUAPULSE AI - ML DATASET PREPARATION")
print("LEVEL 6 - STEP 6.2")
print("=" * 65)

# STEP 1: LOAD FEATURE-ENGINEERED DATASET

df = pd.read_csv(
    "data/processed/aquapulse_feature_engineered.csv"
)

df["date"] = pd.to_datetime(df["date"])

print("\n1. ORIGINAL DATASET")
print("Shape:", df.shape)


# STEP 2: DEFINE DAILY AGGREGATION

def get_mode(series):
    modes = series.mode(dropna=True)

    if len(modes) > 0:
        return modes.iloc[0]

    return np.nan


aggregation = {}

for column in df.columns:

    if column in ["ward", "date", "shortage_status", "data_type"]:
        continue

    if pd.api.types.is_numeric_dtype(df[column]):
        aggregation[column] = "mean"
    else:
        aggregation[column] = get_mode


# STEP 3: CREATE ONE ROW PER WARD PER DATE

daily_df = (
    df.groupby(["ward", "date"])
    .agg(aggregation)
    .reset_index()
)

daily_df = daily_df.sort_values(
    ["ward", "date"]
).reset_index(drop=True)

print("\n2. DAILY DATASET")
print("Daily records:", len(daily_df))
print("Unique wards:", daily_df["ward"].nunique())


# STEP 4: CREATE CURRENT SHORTAGE STATUS

daily_df["current_shortage_status"] = np.where(
    daily_df["supply_demand_gap"] > 0,
    "Shortage",
    "Sufficient"
)


# STEP 5: CREATE NEXT-OBSERVATION TARGET

daily_df["next_shortage_status"] = (
    daily_df.groupby("ward")["current_shortage_status"]
    .shift(-1)
)

print("\n3. NEXT-OBSERVATION TARGET CREATED")

print(
    daily_df["next_shortage_status"]
    .value_counts(dropna=False)
)


# STEP 6: REMOVE ROWS WITHOUT A FUTURE TARGET

ml_df = daily_df.dropna(
    subset=["next_shortage_status"]
).copy()

print("\n4. FINAL ML DATASET")

print("Rows:", len(ml_df))
print("Columns:", len(ml_df.columns))

print("\nTARGET DISTRIBUTION")

print(
    ml_df["next_shortage_status"].value_counts()
)

print("\nMISSING VALUES")

print(
    ml_df.isnull().sum()[
        ml_df.isnull().sum() > 0
    ]
)


# STEP 7: VALIDATE TARGET ALIGNMENT

next_status_check = (
    daily_df.groupby("ward")["current_shortage_status"]
    .shift(-1)
)

expected_target = next_status_check.loc[ml_df.index]

target_correct = (
    ml_df["next_shortage_status"]
    .equals(expected_target)
)

print("\n5. TARGET VALIDATION")
print("Next-observation target correct:", target_correct)

print(
    "Rows without future target removed:",
    len(daily_df) - len(ml_df)
)

print(
    "One record per ward-date:",
    not ml_df.duplicated(["ward", "date"]).any()
)


# STEP 8: SAVE SEPARATE ML DATASET

output_path = Path(
    "data/processed/aquapulse_ml_dataset.csv"
)

output_path.parent.mkdir(
    parents=True,
    exist_ok=True
)

if not target_correct:
    raise ValueError("Target validation failed!")

if ml_df.duplicated(["ward", "date"]).any():
    raise ValueError("Duplicate ward-date records found!")

ml_df.to_csv(output_path, index=False)

print("\n6. ML DATASET SAVED")
print("File:", output_path)
print("Shape:", ml_df.shape)

print("\n" + "=" * 65)
print("ML DATASET PREPARATION COMPLETED")
print("=" * 65)
