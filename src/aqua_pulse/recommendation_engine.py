
from pathlib import Path
import pandas as pd

# Project paths
ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = ROOT / "data" / "processed" / "ward_wise_shortage_analysis.csv"
OUTPUT_FILE = ROOT / "data" / "processed" / "ward_recommendations.csv"


def generate_recommendation(row):

    shortage = row["shortage_percentage"]
    demand = row["average_demand"]
    available = row["average_available"]
    supply_hours = row["average_supply_hours"]

    actions = []

    if shortage >= 70:
        priority = "URGENT"
        actions.append(
            "Prioritise this ward for water-supply review."
        )

    elif shortage >= 50:
        priority = "HIGH"
        actions.append(
            "Review supply allocation and monitor shortage trends."
        )

    else:
        priority = "NORMAL"
        actions.append(
            "Continue routine monitoring of water availability."
        )

    if demand > 0:
        gap_percentage = ((demand - available) / demand) * 100
    else:
        gap_percentage = 0

    if gap_percentage >= 20:
        actions.append(
            "Review the gap between estimated demand and available supply."
        )

    if supply_hours < 8:
        actions.append(
            "Review water distribution schedules and supply hours."
        )

    elif supply_hours < 9:
        actions.append(
            "Monitor supply hours for possible improvement."
        )

    if shortage >= 70 and supply_hours < 8:
        explanation = (
            "Very high shortage combined with relatively low supply hours."
        )
    elif shortage >= 70:
        explanation = (
            "Shortage percentage is above the urgent threshold."
        )
    elif shortage >= 50:
        explanation = (
            "Shortage percentage indicates elevated shortage risk."
        )
    else:
        explanation = (
            "Shortage percentage is below the high-priority threshold."
        )

    return pd.Series({
        "priority": priority,
        "demand_supply_gap_percentage": round(gap_percentage, 2),
        "reason": explanation,
        "recommendations": " | ".join(actions)
    })


def main():

    print("=" * 60)
    print("AQUAPULSE AI - RECOMMENDATION ENGINE")
    print("=" * 60)

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input dataset not found: {INPUT_FILE}"
        )

    df = pd.read_csv(INPUT_FILE)

    required_columns = [
        "ward",
        "average_demand",
        "average_available",
        "average_supply_hours",
        "shortage_percentage"
    ]

    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    recommendations = df.apply(
        generate_recommendation,
        axis=1
    )

    result = pd.concat(
        [df[required_columns], recommendations],
        axis=1
    )

    priority_order = {
        "URGENT": 0,
        "HIGH": 1,
        "NORMAL": 2
    }

    result["_sort"] = result["priority"].map(priority_order)

    result = result.sort_values(
        by=["_sort", "shortage_percentage"],
        ascending=[True, False]
    ).drop(columns="_sort")

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    result.to_csv(OUTPUT_FILE, index=False)

    print("\nPRIORITY SUMMARY")
    print(result["priority"].value_counts())

    print("\nTOP 10 WARD RECOMMENDATIONS")
    print(result.head(10).to_string(index=False))

    print("\nSaved successfully:")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    main()
