
import pandas as pd
import numpy as np

# ============================================================
# AQUAPULSE AI - COMPLETE FEATURE VALIDATION
# LEVEL 5 - STEP 5.9
# ============================================================

print("=" * 65)
print("AQUAPULSE AI - COMPLETE FEATURE VALIDATION")
print("=" * 65)


# STEP 1: LOAD ORIGINAL CLEANED DATASET

df = pd.read_csv("data/processed/aquapulse_cleaned.csv")

df["date"] = pd.to_datetime(df["date"])

print("\n1. ORIGINAL DATASET")
print("Shape:", df.shape)
print("Total records:", len(df))


# STEP 2: BASIC DATA QUALITY

print("\n2. BASIC DATA QUALITY")

print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())


# STEP 3: PER-CAPITA FEATURES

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


# STEP 4: SHORTAGE SEVERITY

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


# STEP 5: POPULATION AND DEMAND FEATURES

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

df["population_category"] = (
    df["ward"].map(population_category)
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


# STEP 6: SUPPLY EFFICIENCY FEATURES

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


# STEP 7: WEATHER FEATURES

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


# STEP 8: DATE FEATURES

df["year"] = df["date"].dt.year

df["day_of_month"] = df["date"].dt.day

df["day_of_week"] = df["date"].dt.day_of_week

df["is_weekend"] = (
    df["day_of_week"] >= 5
).astype(int)

df["quarter"] = df["date"].dt.quarter


# STEP 9: CREATE DAILY WARD HISTORY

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


# STEP 10: HISTORICAL LAG FEATURES

daily_history["previous_demand"] = (
    grouped["daily_avg_demand"].shift(1)
)

daily_history["previous_available"] = (
    grouped["daily_avg_available"].shift(1)
)

daily_history["previous_shortage_gap"] = (
    grouped["daily_avg_gap"].shift(1)
)


# STEP 11: HISTORICAL ROLLING FEATURES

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


# STEP 12: MERGE HISTORICAL FEATURES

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


# STEP 13: FINAL DATASET INFORMATION

print("\n3. FINAL DATASET")

print("Final shape:", df.shape)
print("Original records:", 20000)
print("Final records:", len(df))
print("Engineered features:", 24)


# STEP 14: HISTORICAL MISSING VALUE VALIDATION

print("\n4. HISTORICAL MISSING VALUES")

history_features = historical_columns[2:]

print(df[history_features].isnull().sum())

# Identify first available date for every ward
first_dates = (
    daily_history.groupby("ward", as_index=False)["date"]
    .min()
)

# Find all original observations on those first dates
first_date_rows = df.merge(
    first_dates,
    on=["ward", "date"],
    how="inner"
)

expected_missing = len(first_date_rows)

actual_missing = (
    df["previous_demand"].isna().sum()
)

missing_history_correct = (
    expected_missing == actual_missing
)

print("\nHISTORICAL MISSING VALUE CHECK")

print("Expected missing records:", expected_missing)

print("Actual missing records:", actual_missing)

print(
    "Missing history validation:",
    missing_history_correct
)


# STEP 15: INFINITE VALUE VALIDATION

print("\n5. INFINITE VALUE VALIDATION")

numeric_df = df.select_dtypes(include="number")

infinity_count = (
    np.isinf(numeric_df.to_numpy()).sum()
)

print("Total infinite values:", infinity_count)


# STEP 16: MATHEMATICAL VALIDATION

print("\n6. MATHEMATICAL VALIDATION")

gap_correct = np.allclose(
    df["supply_demand_gap"],
    df["water_demand_litres"]
    - df["water_available_litres"]
)

print("Supply-demand gap correct:", gap_correct)

month_correct = (
    df["month"] == df["date"].dt.month
).all()

print("Month validation correct:", month_correct)


# STEP 17: HISTORICAL VALIDATION

print("\n7. HISTORICAL FEATURE VALIDATION")

first_rows = daily_history.groupby("ward").head(1)

first_rows_correct = (
    first_rows["previous_demand"].isna().all()
    and first_rows["demand_rolling_avg_3"].isna().all()
)

print("First historical records correct:", first_rows_correct)

duplicate_history = (
    daily_history.duplicated(["ward", "date"]).sum()
)

print("Duplicate daily ward records:", duplicate_history)


# STEP 18: ROW COUNT VALIDATION

print("\n8. ROW COUNT VALIDATION")

merge_correct = len(df) == 20000

print("Original row count preserved:", merge_correct)


# STEP 19: FEATURE INVENTORY

engineered_features = [
    "demand_per_person",
    "availability_per_person",
    "shortage_per_person",
    "shortage_severity",
    "population_category",
    "demand_intensity",
    "population_demand_index",
    "supply_fulfillment_pct",
    "water_surplus_litres",
    "water_deficit_pct",
    "rainfall_category",
    "temperature_category",
    "humidity_category",
    "temperature_humidity_interaction",
    "year",
    "day_of_month",
    "day_of_week",
    "is_weekend",
    "quarter",
    "previous_demand",
    "previous_available",
    "previous_shortage_gap",
    "demand_rolling_avg_3",
    "shortage_rolling_avg_3"
]

print("\n9. ENGINEERED FEATURE INVENTORY")

print("Total engineered features:", len(engineered_features))

for index, feature in enumerate(engineered_features, start=1):
    print(f"{index}. {feature}")


# STEP 20: FINAL VALIDATION

all_passed = (
    infinity_count == 0
    and gap_correct
    and month_correct
    and first_rows_correct
    and merge_correct
    and missing_history_correct
    and duplicate_history == 0
)

print("\n" + "=" * 65)

print(
    "FINAL VALIDATION STATUS:",
    "PASSED" if all_passed else "CHECK REQUIRED"
)

print("=" * 65)
