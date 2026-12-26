
import pandas as pd
import numpy as np
from pathlib import Path

# ==========================================
# AQUAPULSE AI - LEVEL 3
# DATA CLEANING AND PREPROCESSING
# ==========================================

# 1. Define project paths
input_path = Path("data/raw/aquapulse_synthetic_raw.csv")
output_path = Path("data/processed/aquapulse_cleaned.csv")
report_path = Path("reports/data_quality_report_level3.csv")

# 2. Load raw dataset
df = pd.read_csv(input_path)

print("=" * 50)
print("AQUAPULSE AI - DATA CLEANING")
print("=" * 50)

print("\nOriginal dataset shape:", df.shape)

# 3. Create initial quality report
quality_before = pd.DataFrame({
    "missing_values": df.isnull().sum(),
    "missing_percentage": (df.isnull().mean() * 100).round(2),
    "data_type": df.dtypes.astype(str)
})

print("\nINITIAL DATA QUALITY:")
print(quality_before)

# 4. Convert date column
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# 5. Remove exact duplicate records
before_duplicates = len(df)
df = df.drop_duplicates().copy()
duplicates_removed = before_duplicates - len(df)

print("\nDuplicates removed:", duplicates_removed)

# 6. Handle missing numerical values
numeric_columns = [
    "rainfall_mm",
    "temperature_c",
    "humidity"
]

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].median())

# 7. Validate numerical values
df["rainfall_mm"] = df["rainfall_mm"].clip(lower=0)
df["humidity"] = df["humidity"].clip(lower=0, upper=100)

# 8. Check missing values after cleaning
print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())

# 9. Check duplicate records
print("\nRemaining duplicates:", df.duplicated().sum())

# 10. Generate final quality report
quality_after = pd.DataFrame({
    "missing_values": df.isnull().sum(),
    "missing_percentage": (df.isnull().mean() * 100).round(2),
    "data_type": df.dtypes.astype(str)
})

quality_after.to_csv(report_path)

# 11. Save cleaned dataset
output_path.parent.mkdir(parents=True, exist_ok=True)
report_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

# 12. Final summary
print("\n" + "=" * 50)
print("LEVEL 3 - CLEANING SUMMARY")
print("=" * 50)

print("Original records:", before_duplicates)
print("Duplicates removed:", duplicates_removed)
print("Final records:", len(df))
print("Final columns:", len(df.columns))
print("Missing values remaining:", df.isnull().sum().sum())
print("Remaining duplicates:", df.duplicated().sum())

print("\nCleaned dataset saved:", output_path)
print("Quality report saved:", report_path)

print("\nCLEANING SCRIPT COMPLETED!")
