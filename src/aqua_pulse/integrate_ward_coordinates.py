from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "processed"

# Load datasets
shortage_df = pd.read_csv(
    DATA_DIR / "ward_wise_shortage_analysis.csv"
)

locations_df = pd.read_csv(
    DATA_DIR / "ward_locations.csv"
)

# Restore ward column from CSV index
if "ward" not in shortage_df.columns:
    shortage_df = shortage_df.rename(
        columns={"Unnamed: 0": "ward"}
    )

# Merge shortage statistics with coordinates
geo_df = pd.merge(
    shortage_df,
    locations_df,
    on="ward",
    how="inner"
)

# Validate merge
print("=" * 60)
print("AQUAPULSE AI - GEO DATA INTEGRATION")
print("=" * 60)

print("\nTOTAL MATCHED WARDS:", len(geo_df))
print("\nMISSING VALUES:")
print(geo_df.isnull().sum())

print("\nGEO DATA SAMPLE:")
print(geo_df.head(10).to_string(index=False))

# Save
output_path = DATA_DIR / "geospatial_shortage_analysis.csv"
geo_df.to_csv(output_path, index=False)

print("\nSaved:", output_path)
print("\nGEO DATA INTEGRATION COMPLETED")