
import pandas as pd
import numpy as np

df = pd.read_csv("data/processed/aquapulse_cleaned.csv")

# Calculate per-person demand
df["demand_per_person"] = (
    df["water_demand_litres"] / df["population"]
)

# Recalculate supply-demand gap
expected_gap = (
    df["water_demand_litres"] -
    df["water_available_litres"]
)

# Recalculate supply-demand ratio
expected_ratio = (
    df["water_available_litres"] /
    df["water_demand_litres"]
).round(3)

# Recalculate shortage status
expected_status = np.where(
    expected_gap > 0,
    "Shortage",
    "Sufficient"
)

print("=" * 60)
print("WATER CALCULATION VALIDATION")
print("=" * 60)

print("\nDEMAND PER PERSON:")
print(df["demand_per_person"].describe().round(2))

print("\nGAP CALCULATION CORRECT:",
      (df["supply_demand_gap"] == expected_gap).all())

print("RATIO CALCULATION CORRECT:",
      (df["supply_demand_ratio"] == expected_ratio).all())

print("SHORTAGE STATUS CORRECT:",
      (df["shortage_status"] == expected_status).all())

print("\nSUPPLY-DEMAND STATUS:")
print(df["shortage_status"].value_counts())

print("\nVALIDATION COMPLETED!")
