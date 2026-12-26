from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "processed"

# Load shortage risk predictions
df = pd.read_csv(DATA_DIR / "shortage_risk_predictions.csv")

print("=" * 60)
print("AQUAPULSE AI - RISK CATEGORY ANALYSIS")
print("=" * 60)

# Risk category summary
summary = (
    df.groupby("risk_level")
    .agg(
        total_records=("risk_level", "count"),
        average_probability=("shortage_probability", "mean"),
        minimum_probability=("shortage_probability", "min"),
        maximum_probability=("shortage_probability", "max")
    )
    .round(4)
)

print("\nRISK CATEGORY SUMMARY:")
print(summary)

# Sort risk levels
risk_order = ["Low", "Medium", "High"]

summary = summary.reindex(risk_order)

# Save summary
output_path = DATA_DIR / "risk_category_summary.csv"
summary.to_csv(output_path)

print("\nRISK CATEGORY COUNTS:")
print(df["risk_level"].value_counts().reindex(risk_order))

print("\nHIGHEST RISK PREDICTIONS:")
print(
    df.nlargest(10, "shortage_probability").to_string(index=False)
)

print("\nLOWEST RISK PREDICTIONS:")
print(
    df.nsmallest(10, "shortage_probability").to_string(index=False)
)

print("\nSummary saved:", output_path)
print("\nRISK CATEGORY ANALYSIS COMPLETED")