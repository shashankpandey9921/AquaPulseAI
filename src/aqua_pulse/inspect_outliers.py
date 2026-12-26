
import pandas as pd

df = pd.read_csv("data/processed/aquapulse_cleaned.csv")

columns = [
    "rainfall_mm",
    "temperature_c",
    "humidity",
    "water_available_litres"
]

print("=" * 60)
print("AQUAPULSE AI - OUTLIER VALUE INSPECTION")
print("=" * 60)

for column in columns:

    q1 = df[column].quantile(0.25)
    q3 = df[column].quantile(0.75)

    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    outliers = df[
        (df[column] < lower) |
        (df[column] > upper)
    ]

    print(f"\nCOLUMN: {column}")
    print("Minimum:", df[column].min())
    print("Maximum:", df[column].max())
    print("IQR lower bound:", round(lower, 2))
    print("IQR upper bound:", round(upper, 2))
    print("Outlier count:", len(outliers))

    print("\nSample outlier values:")
    print(outliers[["ward", "date", column]].head(5))

print("\nINSPECTION COMPLETED!")
