from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "processed"

# Load datasets
df = pd.read_csv(DATA_DIR / "aquapulse_feature_engineered.csv")

# Ward-wise shortage analysis
ward_summary = (
    df.groupby("ward")
    .agg(
        total_records=("shortage_status", "count"),
        shortage_records=("shortage_status",
                          lambda x: (x == "Shortage").sum()),
        average_demand=("water_demand_litres", "mean"),
        average_available=("water_available_litres", "mean"),
        average_supply_hours=("daily_supply_hours", "mean")
    )
)

ward_summary["shortage_percentage"] = (
    ward_summary["shortage_records"]
    / ward_summary["total_records"] * 100
).round(2)

ward_summary = ward_summary.round(2)

ward_summary = ward_summary.sort_values(
    "shortage_percentage",
    ascending=False
)

# Save results
output_path = DATA_DIR / "ward_wise_shortage_analysis.csv"
ward_summary.to_csv(output_path)

print("=" * 60)
print("AQUAPULSE AI - WARD-WISE SHORTAGE ANALYSIS")
print("=" * 60)

print("\nTOTAL WARDS:", len(ward_summary))

print("\nTOP 10 HIGH SHORTAGE WARDS:")
print(ward_summary.head(10).to_string())

print("\nTOP 10 LOW SHORTAGE WARDS:")
print(ward_summary.tail(10).to_string())

print("\nOVERALL SHORTAGE PERCENTAGE:")
print(
    round(
        (df["shortage_status"] == "Shortage").mean() * 100,
        2
    ),
    "%"
)

print("\nResults saved:", output_path)
print("\nWARD-WISE ANALYSIS COMPLETED")