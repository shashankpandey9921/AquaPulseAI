
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/aquapulse_cleaned.csv")

# Columns for outlier detection
columns = [
    "population",
    "water_demand_litres",
    "daily_supply_hours",
    "rainfall_mm",
    "temperature_c",
    "humidity",
    "water_available_litres"
]

results = []

print("=" * 60)
print("AQUAPULSE AI - OUTLIER DETECTION")
print("=" * 60)

# IQR method
for column in columns:

    q1 = df[column].quantile(0.25)
    q3 = df[column].quantile(0.75)

    iqr = q3 - q1

    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    outliers = df[
        (df[column] < lower_bound) |
        (df[column] > upper_bound)
    ]

    results.append({
        "column": column,
        "lower_bound": round(lower_bound, 2),
        "upper_bound": round(upper_bound, 2),
        "outlier_count": len(outliers)
    })

# Display results
result_df = pd.DataFrame(results)

print(result_df.to_string(index=False))

# Save report separately
result_df.to_csv(
    "reports/outlier_detection_report.csv",
    index=False
)

print("\nOutlier report saved successfully!")

