import pandas as pd
import numpy as np
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv(
    "data/processed/aquapulse_cleaned.csv",
    parse_dates=["date"]
)

# Validation checks
checks = {
    "Total records": len(df),
    "Total columns": len(df.columns),
    "Missing values": int(df.isnull().sum().sum()),
    "Duplicate records": int(df.duplicated().sum()),
    "Unique wards": int(df["ward"].nunique()),
    "Invalid population": int((df["population"] <= 0).sum()),
    "Invalid demand": int((df["water_demand_litres"] <= 0).sum()),
    "Invalid supply": int((df["water_available_litres"] < 0).sum()),
    "Invalid supply hours": int(
        (~df["daily_supply_hours"].between(3, 12)).sum()
    ),
    "Incorrect gap calculations": int(
        (
            df["supply_demand_gap"]
            != df["water_demand_litres"] - df["water_available_litres"]
        ).sum()
    ),
    "Incorrect shortage labels": int(
        (
            df["shortage_status"]
            != np.where(
                df["supply_demand_gap"] > 0,
                "Shortage",
                "Sufficient"
            )
        ).sum()
    ),
    "Non-synthetic records": int(
        (df["data_type"] != "Synthetic").sum()
    )
}

report = pd.DataFrame(
    list(checks.items()),
    columns=["Validation Check", "Result"]
)

# Save a separate final report
Path("reports").mkdir(exist_ok=True)

report.to_csv(
    "reports/level3_final_validation_report.csv",
    index=False
)

print(report.to_string(index=False))

print("\nFinal report saved successfully!")