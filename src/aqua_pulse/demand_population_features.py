
import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("data/processed/aquapulse_cleaned.csv")

# -----------------------------------------
# FEATURE 1: POPULATION CATEGORY
# -----------------------------------------

# Get one population value per ward
ward_population = df.groupby("ward")["population"].first()

# Calculate population thresholds
low_threshold = ward_population.quantile(0.33)
high_threshold = ward_population.quantile(0.67)

# Classify wards
df["population_category"] = pd.cut(
    df["population"],
    bins=[-np.inf, low_threshold, high_threshold, np.inf],
    labels=["Low", "Medium", "High"],
    include_lowest=True
)

# -----------------------------------------
# FEATURE 2: DEMAND INTENSITY
# -----------------------------------------

# Water demand per person per supply hour
df["demand_intensity"] = (
    df["water_demand_litres"]
    / (df["population"] * df["daily_supply_hours"])
)

# -----------------------------------------
# FEATURE 3: POPULATION-ADJUSTED
# DEMAND INDEX
# -----------------------------------------

# Calculate demand per person
df["demand_per_person"] = (
    df["water_demand_litres"] / df["population"]
)

# Calculate average demand per person
average_demand = df["demand_per_person"].mean()

# Calculate index
df["population_demand_index"] = (
    df["demand_per_person"] / average_demand
) * 100

# -----------------------------------------
# RESULTS
# -----------------------------------------

print("=" * 60)
print("AQUAPULSE AI - DEMAND & POPULATION FEATURES")
print("=" * 60)

print("\nPOPULATION CATEGORY DISTRIBUTION:")
print(df["population_category"].value_counts())

print("\nDEMAND INTENSITY SUMMARY:")
print(df["demand_intensity"].describe().round(3))

print("\nPOPULATION DEMAND INDEX SUMMARY:")
print(df["population_demand_index"].describe().round(2))

print("\nSAMPLE RECORDS:")
print(
    df[
        [
            "ward",
            "population",
            "population_category",
            "demand_intensity",
            "population_demand_index"
        ]
    ].head(15).to_string(index=False)
)

print("\nMISSING VALUES:")
print(
    df[
        [
            "population_category",
            "demand_intensity",
            "population_demand_index"
        ]
    ].isnull().sum()
)

print("\nFEATURE ENGINEERING COMPLETED!")
