
import pandas as pd
import numpy as np
from pathlib import Path

# ============================================================
# AQUAPULSE AI - FINAL FEATURE-ENGINEERED DATASET
# LEVEL 5 - STEP 5.10
# ============================================================

print("=" * 65)
print("AQUAPULSE AI - FINAL DATASET GENERATION")
print("=" * 65)

# STEP 1: LOAD CLEANED DATASET

input_path = Path("data/processed/aquapulse_cleaned.csv")
output_path = Path("data/processed/aquapulse_feature_engineered.csv")

df = pd.read_csv(input_path)
df["date"] = pd.to_datetime(df["date"])

original_rows = len(df)

print("\n1. ORIGINAL DATASET")
print("Shape:", df.shape)


# STEP 2: PER-CAPITA FEATURES

df["demand_per_person"] = (
    df["water_demand_litres"] / df["population"]
)

df["availability_per_person"] = (
    df["water_available_litres"] / df["population"]
)

df["shortage_per_person"] = (
    df["supply_demand_gap"].clip(lower=0)
    / df["population"]
)


# STEP 3: SHORTAGE SEVERITY

def classify_shortage(value):
    if value == 0:
        return "No Shortage"
    elif value <= 20:
        return "Low"
    elif value <= 40:
        return "Moderate"
    elif value <= 60:
        return "High"
    else:
        return "Critical"


df["shortage_severity"] = (
    df["shortage_per_person"].apply(classify_shortage)
)


# STEP 4: POPULATION AND DEMAND FEATURES

population_by_ward = (
    df.groupby("ward")["population"].first()
)

q33 = population_by_ward.quantile(0.33)
q67 = population_by_ward.quantile(0.67)

population_category = pd.cut(
    population_by_ward,
    bins=[-np.inf, q33, q67, np.inf],
    labels=["Low", "Medium", "High"],
    include_lowest=True
)

df["population_category"] = df["ward"].map(
    population_category
)

df["demand_intensity"] = (
    df["water_demand_litres"]
    / (df["population"] * df["daily_supply_hours"])
)

df["population_demand_index"] = (
    df["demand_per_person"]
    / df["demand_per_person"].mean()
    * 100
)


# STEP 5: SUPPLY EFFICIENCY FEATURES

df["supply_fulfillment_pct"] = (
    df["water_available_litres"]
    / df["water_demand_litres"]
    * 100
)

df["water_surplus_litres"] = (
    df["supply_demand_gap"].clip(upper=0).abs()
)

df["water_deficit_pct"] = (
    df["supply_demand_gap"].clip(lower=0)
    / df["water_demand_litres"]
    * 100
)


# STEP 6: WEATHER FEATURES

weather_columns = [
    ("rainfall_mm", "rainfall_category"),
    ("temperature_c", "temperature_category"),
    ("humidity", "humidity_category")
]

for column, new_column in weather_columns:
    df[new_column] = pd.qcut(
        df[column].rank(method="first"),
        q=3,
        labels=["Low", "Moderate", "High"]
    )

df["temperature_humidity_interaction"] = (
    df["temperature_c"] * df["humidity"] / 100
)


# STEP 7: DATE FEATURES

df["year"] = df["date"].dt.year
df["day_of_month"] = df["date"].dt.day
df["day_of_week"] = df["date"].dt.day_of_week

df["is_weekend"] = (
    df["day_of_week"] >= 5
).astype(int)

df["quarter"] = df["date"].dt.quarter


# STEP 8: HISTORICAL WARD FEATURES

daily_history = (
    df.groupby(["ward", "date"], as_index=False)
    .agg(
        daily_avg_demand=("water_demand_litres", "mean"),
        daily_avg_available=("water_available_litres", "mean"),
        daily_avg_gap=("supply_demand_gap", "mean")
    )
    .sort_values(["ward", "date"])
    .reset_index(drop=True)
)

grouped = daily_history.groupby("ward", sort=False)

daily_history["previous_demand"] = (
    grouped["daily_avg_demand"].shift(1)
)

daily_history["previous_available"] = (
    grouped["daily_avg_available"].shift(1)
)

daily_history["previous_shortage_gap"] = (
    grouped["daily_avg_gap"].shift(1)
)

daily_history["demand_rolling_avg_3"] = (
    daily_history.groupby("ward")["daily_avg_demand"]
    .transform(
        lambda s: s.shift(1).rolling(
            3, min_periods=1
        ).mean()
    )
)

daily_history["shortage_rolling_avg_3"] = (
    daily_history.groupby("ward")["daily_avg_gap"]
    .transform(
        lambda s: s.shift(1).rolling(
            3, min_periods=1
        ).mean()
    )
)


# STEP 9: MERGE HISTORICAL FEATURES

historical_columns = [
    "ward",
    "date",
    "previous_demand",
    "previous_available",
    "previous_shortage_gap",
    "demand_rolling_avg_3",
    "shortage_rolling_avg_3"
]

df = df.merge(
    daily_history[historical_columns],
    on=["ward", "date"],
    how="left",
    validate="many_to_one"
)


# STEP 10: FINAL VALIDATION

print("\n2. FINAL DATASET VALIDATION")

expected_shape = (20000, 39)

print("Final shape:", df.shape)
print("Original rows:", original_rows)
print("Final rows:", len(df))
print("Total columns:", len(df.columns))

history_features = historical_columns[2:]

expected_missing = len(
    df.merge(
        daily_history.groupby("ward", as_index=False)["date"]
        .min(),
        on=["ward", "date"],
        how="inner"
    )
)

actual_missing = df["previous_demand"].isna().sum()

infinity_count = np.isinf(
    df.select_dtypes(include="number").to_numpy()
).sum()

checks = {
    "Expected shape": df.shape == expected_shape,
    "Original row count preserved": len(df) == original_rows,
    "Expected historical missing values": (
        expected_missing == actual_missing
    ),
    "All historical columns have matching missing counts": (
        df[history_features].isna().sum().nunique() == 1
        and df[history_features].isna().sum().iloc[0] == actual_missing
    ),
    "No infinite values": infinity_count == 0,
    "No duplicate daily ward records": (
        daily_history.duplicated(["ward", "date"]).sum() == 0
    )
}

for check, result in checks.items():
    print(f"{check}: {result}")

all_passed = all(checks.values())

if not all_passed:
    print("\nFINAL DATASET NOT SAVED.")
    raise ValueError("Validation failed. Check the results above.")


# STEP 11: SAVE FINAL DATASET

output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("\n3. FINAL DATASET SAVED")

print("File:", output_path)
print("Shape:", df.shape)
print("Engineered features: 24")

print("\n" + "=" * 65)
print("FINAL DATASET GENERATION: SUCCESS")
print("=" * 65)
