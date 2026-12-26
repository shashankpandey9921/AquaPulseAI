from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "processed"

df = pd.read_csv(DATA_DIR / "shortage_risk_predictions.csv")

# Generate warning messages
def generate_warning(row):
    probability = row["shortage_probability"]

    if probability >= 0.70:
        return "URGENT: High shortage risk. Immediate monitoring required."

    elif probability >= 0.30:
        return "WARNING: Moderate shortage risk. Monitor water supply."

    else:
        return "NORMAL: Low shortage risk. Continue routine monitoring."

df["warning_message"] = df.apply(generate_warning, axis=1)

# Save early warning report
output_path = DATA_DIR / "early_warning_report.csv"
df.to_csv(output_path, index=False)

print("=" * 60)
print("AQUAPULSE AI - EARLY WARNING SYSTEM")
print("=" * 60)

print("\nWARNING DISTRIBUTION:")
print(df["risk_level"].value_counts())

print("\nWARNING MESSAGE SUMMARY:")
print(df["warning_message"].value_counts())

print("\nURGENT ALERTS:")
print(
    df[df["risk_level"] == "High"]
    .head(10)
    .to_string(index=False)
)

print("\nResults saved:", output_path)
print("\nEARLY WARNING SYSTEM COMPLETED")