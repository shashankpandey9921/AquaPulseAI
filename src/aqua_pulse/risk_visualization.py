from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "processed"
OUTPUT_DIR = ROOT / "reports" / "figures"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_DIR / "shortage_risk_predictions.csv")

# 1. Risk distribution
risk_counts = df["risk_level"].value_counts().reindex(
    ["Low", "Medium", "High"]
)

plt.figure(figsize=(8, 5))
risk_counts.plot(kind="bar")
plt.title("Water Shortage Risk Distribution")
plt.xlabel("Risk Level")
plt.ylabel("Number of Records")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "risk_distribution.png", dpi=300)
plt.show()

# 2. Shortage probability distribution
plt.figure(figsize=(8, 5))
plt.hist(df["shortage_probability"], bins=30)
plt.title("Shortage Probability Distribution")
plt.xlabel("Shortage Probability")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "shortage_probability_distribution.png", dpi=300)
plt.show()

print("Risk visualization completed.")
print("Charts saved in:", OUTPUT_DIR)