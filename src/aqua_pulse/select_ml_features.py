
import pandas as pd
from pathlib import Path

# Load ML dataset
df = pd.read_csv(
    "data/processed/aquapulse_ml_dataset.csv"
)

# Target column
target = "next_shortage_status"

# Exclude leakage and unnecessary columns
exclude_columns = [
    "ward",
    "date",
    "shortage_status",
    "supply_demand_gap",
    "shortage_per_person",
    "shortage_severity",
    "supply_fulfillment_pct",
    "water_surplus_litres",
    "water_deficit_pct",
    "supply_demand_ratio",
    "current_shortage_status",
    "data_type",
    "next_shortage_status"
]

# Select input features
X = df.drop(columns=exclude_columns, errors="ignore")
y = df[target]

# Display results
print("=" * 60)
print("AQUAPULSE AI - FEATURE SELECTION")
print("=" * 60)

print("\nINPUT FEATURES:")
for i, column in enumerate(X.columns, 1):
    print(f"{i}. {column}")

print("\nTotal input features:", X.shape[1])
print("Target:", target)
print("Target records:", len(y))

print("\nFEATURE DATA TYPES:")
print(X.dtypes)

print("\nMISSING VALUES:")
print(X.isnull().sum()[X.isnull().sum() > 0])

print("\nTARGET DISTRIBUTION:")
print(y.value_counts())

# Save selected features
output = X.copy()
output[target] = y

Path("data/processed").mkdir(
    parents=True, exist_ok=True
)

output.to_csv(
    "data/processed/aquapulse_selected_features.csv",
    index=False
)

print("\nSaved: data/processed/aquapulse_selected_features.csv")
print("Final shape:", output.shape)
print("\nFEATURE SELECTION COMPLETED")

