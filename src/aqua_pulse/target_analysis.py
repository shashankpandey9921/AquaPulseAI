
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[2]

df = pd.read_csv(
    ROOT / "data/processed/aquapulse_ml_dataset.csv"
)

df["date"] = pd.to_datetime(df["date"])

print("=" * 65)
print("AQUAPULSE AI - TARGET RELATIONSHIP ANALYSIS")
print("=" * 65)

# 1. Target distribution
print("\n1. NEXT SHORTAGE TARGET DISTRIBUTION")
print(df["next_shortage_status"].value_counts())
print(
    (df["next_shortage_status"].value_counts(normalize=True) * 100)
    .round(2)
)

# 2. Current vs next shortage relationship
print("\n2. CURRENT VS NEXT SHORTAGE")

if "current_shortage_status" in df.columns:
    print(pd.crosstab(
        df["current_shortage_status"],
        df["next_shortage_status"],
        normalize="index"
    ).round(3))

# 3. Supply-demand variables by target
print("\n3. FEATURE MEANS BY NEXT TARGET")

features = [
    "water_demand_litres",
    "water_available_litres",
    "daily_supply_hours",
    "demand_per_person",
    "availability_per_person",
    "previous_demand",
    "previous_available",
    "previous_shortage_gap",
    "demand_rolling_avg_3",
    "shortage_rolling_avg_3"
]

available_features = [c for c in features if c in df.columns]

print(
    df.groupby("next_shortage_status")[available_features]
    .mean()
    .round(2)
    .T.to_string()
)

# 4. Target distribution by ward
print("\n4. SHORTAGE RATE BY WARD")

ward_analysis = (
    df.groupby("ward")["next_shortage_status"]
    .apply(lambda x: (x == "Shortage").mean() * 100)
    .sort_values()
)

print(ward_analysis.round(2).to_string())

print("\nWard shortage rate statistics:")
print(ward_analysis.describe().round(2))

# 5. Target distribution by month
print("\n5. SHORTAGE RATE BY MONTH")

df["month_number"] = df["date"].dt.month

month_analysis = (
    df.groupby("month_number")["next_shortage_status"]
    .apply(lambda x: (x == "Shortage").mean() * 100)
)

print(month_analysis.round(2).to_string())

# 6. Target distribution by year
print("\n6. SHORTAGE RATE BY YEAR")

df["year_number"] = df["date"].dt.year

year_analysis = (
    df.groupby("year_number")["next_shortage_status"]
    .apply(lambda x: (x == "Shortage").mean() * 100)
)

print(year_analysis.round(2).to_string())

# 7. Consecutive target consistency by ward
print("\n7. NEXT TARGET TRANSITION ANALYSIS")

df = df.sort_values(["ward", "date"])

df["previous_target"] = (
    df.groupby("ward")["next_shortage_status"].shift(1)
)

valid = df.dropna(subset=["previous_target"])

print(pd.crosstab(
    valid["previous_target"],
    valid["next_shortage_status"],
    normalize="index"
).round(3))

# 8. Relationship between current gap and next target
print("\n8. CURRENT GAP VS NEXT TARGET")

if "supply_demand_gap" in df.columns:
    print(
        df.groupby("next_shortage_status")["supply_demand_gap"]
        .agg(["mean", "median", "std", "min", "max"])
        .round(2)
    )

# 9. Missing values
print("\n9. MISSING VALUES")
print(df.isnull().sum()[df.isnull().sum() > 0])

print("\nTARGET ANALYSIS COMPLETED")
