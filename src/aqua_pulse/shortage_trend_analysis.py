from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "processed"

df = pd.read_csv(DATA_DIR / "aquapulse_feature_engineered.csv")

df["date"] = pd.to_datetime(df["date"])

# Monthly shortage analysis
df["year_month"] = df["date"].dt.to_period("M").astype(str)

monthly = (
    df.groupby("year_month")
    .agg(
        total_records=("shortage_status", "count"),
        shortage_records=("shortage_status",
                          lambda x: (x == "Shortage").sum()),
        average_demand=("water_demand_litres", "mean"),
        average_available=("water_available_litres", "mean")
    )
)

monthly["shortage_percentage"] = (
    monthly["shortage_records"] / monthly["total_records"] * 100
).round(2)

monthly = monthly.round(2)

output_path = DATA_DIR / "monthly_shortage_trends.csv"
monthly.to_csv(output_path)

print("=" * 60)
print("AQUAPULSE AI - SHORTAGE TREND ANALYSIS")
print("=" * 60)

print("\nMONTHLY SHORTAGE TRENDS:")
print(monthly.to_string())

print("\nHIGHEST SHORTAGE MONTH:")
print(monthly["shortage_percentage"].idxmax())

print("\nLOWEST SHORTAGE MONTH:")
print(monthly["shortage_percentage"].idxmin())

print("\nAVERAGE MONTHLY SHORTAGE:")
print(round(monthly["shortage_percentage"].mean(), 2), "%")

print("\nResults saved:", output_path)
print("\nSHORTAGE TREND ANALYSIS COMPLETED")