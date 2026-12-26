
import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("data/processed/aquapulse_cleaned.csv")

# 1. Supply fulfillment percentage
df["supply_fulfillment_pct"] = (
    df["water_available_litres"]
    / df["water_demand_litres"]
) * 100

# 2. Water surplus
df["water_surplus_litres"] = np.maximum(
    df["water_available_litres"]
    - df["water_demand_litres"],
    0
)

# 3. Water deficit percentage
df["water_deficit_pct"] = (
    df["supply_demand_gap"].clip(lower=0)
    / df["water_demand_litres"]
) * 100

# Display results
print("=" * 60)
print("AQUAPULSE AI - SUPPLY EFFICIENCY FEATURES")
print("=" * 60)

print("\nSUPPLY FULFILLMENT SUMMARY:")
print(df["supply_fulfillment_pct"].describe().round(2))

print("\nWATER SURPLUS SUMMARY:")
print(df["water_surplus_litres"].describe().round(2))

print("\nWATER DEFICIT SUMMARY:")
print(df["water_deficit_pct"].describe().round(2))

print("\nSAMPLE RECORDS:")
print(
    df[
        [
            "ward",
            "water_demand_litres",
            "water_available_litres",
            "supply_fulfillment_pct",
            "water_surplus_litres",
            "water_deficit_pct"
        ]
    ].head(10).to_string(index=False)
)

print("\nMISSING VALUES:")
print(
    df[
        [
            "supply_fulfillment_pct",
            "water_surplus_litres",
            "water_deficit_pct"
        ]
    ].isnull().sum()
)

print("\nSUPPLY EFFICIENCY FEATURE ENGINEERING COMPLETED!")
