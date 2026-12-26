from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "processed"

# Load existing ward names
df = pd.read_csv(DATA_DIR / "aquapulse_feature_engineered.csv")

wards = sorted(df["ward"].unique())

# Approximate Bhubaneswar reference point
center_lat = 20.2961
center_lon = 85.8245

# Generate reproducible simulated coordinates
np.random.seed(42)

locations = pd.DataFrame({
    "ward": wards,
    "latitude": center_lat + np.random.uniform(-0.035, 0.035, len(wards)),
    "longitude": center_lon + np.random.uniform(-0.035, 0.035, len(wards))
})

locations["coordinate_type"] = "Simulated"

output_path = DATA_DIR / "ward_locations.csv"
locations.to_csv(output_path, index=False)

print("=" * 60)
print("AQUAPULSE AI - WARD LOCATION DATASET")
print("=" * 60)

print("\nTOTAL WARDS:", len(locations))
print("\nSAMPLE LOCATIONS:")
print(locations.head(10).to_string(index=False))

print("\nMISSING COORDINATES:")
print(locations[["latitude", "longitude"]].isnull().sum())

print("\nSaved:", output_path)
print("\nWARD LOCATION DATASET COMPLETED")