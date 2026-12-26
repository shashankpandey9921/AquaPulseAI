
import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("data/processed/aquapulse_cleaned.csv")

# Calculate shortage per person
df["shortage_per_person"] = (
    np.maximum(df["supply_demand_gap"], 0)
    / df["population"]
)

# Classify shortage severity
def classify_shortage(shortage):

    if shortage == 0:
        return "No Shortage"

    elif shortage <= 20:
        return "Low"

    elif shortage <= 40:
        return "Moderate"

    elif shortage <= 60:
        return "High"

    else:
        return "Critical"


df["shortage_severity"] = (
    df["shortage_per_person"].apply(classify_shortage)
)

# Display results
print("=" * 55)
print("AQUAPULSE AI - SHORTAGE SEVERITY CLASSIFICATION")
print("=" * 55)

print("\nSEVERITY DISTRIBUTION:")
print(df["shortage_severity"].value_counts())

print("\nSEVERITY PERCENTAGE:")
print(
    (df["shortage_severity"].value_counts(normalize=True) * 100)
    .round(2)
)

print("\nSAMPLE RECORDS:")
print(
    df[
        [
            "ward",
            "shortage_per_person",
            "shortage_severity"
        ]
    ].head(15).to_string(index=False)
)

print("\nMISSING VALUES:")
print(df["shortage_severity"].isnull().sum())

print("\nCLASSIFICATION COMPLETED!")
