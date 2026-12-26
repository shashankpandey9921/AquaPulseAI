
import pandas as pd

# ============================================================
# AQUAPULSE AI - HISTORICAL WARD FEATURE ENGINEERING
# STEP 5.8
# ============================================================

# STEP 1: LOAD DATA
df = pd.read_csv("data/processed/aquapulse_cleaned.csv")

df["date"] = pd.to_datetime(df["date"])

print("=" * 60)
print("AQUAPULSE AI - HISTORICAL WARD FEATURE ENGINEERING")
print("=" * 60)

print("\nORIGINAL DATASET")
print("Total records:", len(df))
print("Unique wards:", df["ward"].nunique())


# STEP 2: CREATE DAILY WARD-LEVEL HISTORY
daily_history = (
    df.groupby(["ward", "date"], as_index=False)
    .agg(
        daily_avg_demand=("water_demand_litres", "mean"),
        daily_avg_available=("water_available_litres", "mean"),
        daily_avg_gap=("supply_demand_gap", "mean"),
        observations_count=("water_demand_litres", "size")
    )
)

daily_history = daily_history.sort_values(
    ["ward", "date"]
).reset_index(drop=True)

print("\nDAILY HISTORY")
print("Daily ward-date records:", len(daily_history))
print(
    "Duplicate ward-date records:",
    daily_history.duplicated(["ward", "date"]).sum()
)


# STEP 3: CREATE HISTORICAL FEATURES
# All historical features use previous available dates only.

grouped = daily_history.groupby("ward", sort=False)

# Previous available observation
daily_history["previous_demand"] = (
    grouped["daily_avg_demand"].shift(1)
)

daily_history["previous_available"] = (
    grouped["daily_avg_available"].shift(1)
)

daily_history["previous_shortage_gap"] = (
    grouped["daily_avg_gap"].shift(1)
)


# STEP 4: ROLLING AVERAGES
# Shift first, then calculate rolling averages.
# This prevents current-date values from entering history.

daily_history["demand_rolling_avg_3"] = (
    daily_history.groupby("ward")["daily_avg_demand"]
    .transform(lambda s: s.shift(1).rolling(3, min_periods=1).mean())
)

daily_history["shortage_rolling_avg_3"] = (
    daily_history.groupby("ward")["daily_avg_gap"]
    .transform(lambda s: s.shift(1).rolling(3, min_periods=1).mean())
)


# STEP 5: CHECK HISTORICAL FEATURES
historical_columns = [
    "previous_demand",
    "previous_available",
    "previous_shortage_gap",
    "demand_rolling_avg_3",
    "shortage_rolling_avg_3"
]

print("\nHISTORICAL FEATURE SUMMARY")
print(daily_history[historical_columns].describe())


# STEP 6: VALIDATE FIRST RECORD OF EACH WARD
first_records = daily_history.groupby("ward").head(1)

print("\nFIRST RECORD VALIDATION")
print(
    "First records across wards:",
    len(first_records)
)

print(
    "First records with missing previous demand:",
    first_records["previous_demand"].isna().sum()
)

print(
    "First records with missing rolling demand:",
    first_records["demand_rolling_avg_3"].isna().sum()
)


# STEP 7: VALIDATE MISSING VALUES
print("\nMISSING VALUES")
print(daily_history[historical_columns].isna().sum())


# STEP 8: DISPLAY SAMPLE RECORDS
print("\nHISTORICAL FEATURE SAMPLE")

print(
    daily_history[
        [
            "ward",
            "date",
            "daily_avg_demand",
            "previous_demand",
            "demand_rolling_avg_3",
            "previous_shortage_gap",
            "shortage_rolling_avg_3"
        ]
    ].head(15).to_string(index=False)
)

# STEP 10: HISTORICAL FEATURE VALIDATION

print("\nHISTORICAL FEATURE VALIDATION")

# Check previous demand calculation
expected_previous = (
    daily_history.groupby("ward")["daily_avg_demand"].shift(1)
)

previous_demand_correct = (
    daily_history["previous_demand"].equals(expected_previous)
)

print("Previous demand calculation correct:",
      previous_demand_correct)

# Check rolling average calculation
expected_rolling = (
    daily_history.groupby("ward")["daily_avg_demand"]
    .transform(
        lambda s: s.shift(1).rolling(3, min_periods=1).mean()
    )
)

rolling_correct = (
    daily_history["demand_rolling_avg_3"].equals(expected_rolling)
)

print("Rolling demand calculation correct:",
      rolling_correct)

# Check first observation of every ward
first_rows = daily_history.groupby("ward").head(1)

first_rows_correct = (
    first_rows["previous_demand"].isna().all()
    and first_rows["demand_rolling_avg_3"].isna().all()
)

print("First observation validation correct:",
      first_rows_correct)

# Check for duplicate ward-date records
duplicates_after = daily_history.duplicated(
    ["ward", "date"]
).sum()

print("Duplicate ward-date records:", duplicates_after)

# Overall validation
all_checks_passed = (
    previous_demand_correct
    and rolling_correct
    and first_rows_correct
    and duplicates_after == 0
)

print("\nALL HISTORICAL CHECKS PASSED:", all_checks_passed)


# STEP 9: COMPLETION
print("\n" + "=" * 60)
print("HISTORICAL WARD FEATURE ENGINEERING COMPLETED!")
print("=" * 60)
