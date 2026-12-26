
import pandas as pd

df = pd.read_csv("data/processed/aquapulse_cleaned.csv")

# Calculate IQR limits
column = "water_available_litres"

q1 = df[column].quantile(0.25)
q3 = df[column].quantile(0.75)
iqr = q3 - q1

lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

# Extract unusual supply records
outliers = df[
    (df[column] < lower) |
    (df[column] > upper)
].copy()

# Show related information
columns_to_show = [
    "ward",
    "date",
    "population",
    "water_demand_litres",
    "daily_supply_hours",
    "water_available_litres",
    "supply_demand_ratio",
    "supply_demand_gap"
]

outliers = outliers.sort_values(
    by="water_available_litres",
    ascending=False
)

print("=" * 70)
print("WATER AVAILABILITY OUTLIER INVESTIGATION")
print("=" * 70)

print("\nNumber of unusual records:", len(outliers))

print("\nPopulation range in unusual records:")
print(outliers["population"].describe())

print("\nHighest 20 unusual supply records:")
print(outliers[columns_to_show].to_string(index=False))

print("\nInvestigation completed!")
