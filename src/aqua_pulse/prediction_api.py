
from pathlib import Path

import pandas as pd
from fastapi import APIRouter, HTTPException, Query

router = APIRouter()

ROOT = Path(__file__).resolve().parents[2]

DATA_FILE = ROOT / "data/processed/shortage_risk_predictions.csv"


def load_predictions():
    if not DATA_FILE.exists():
        raise HTTPException(
            status_code=404,
            detail="Shortage prediction dataset not found."
        )

    return pd.read_csv(DATA_FILE)


@router.get("/predictions")
def get_predictions(
    limit: int = Query(default=20, ge=1, le=1000)
):
    df = load_predictions()

    records = df.head(limit).copy()
    records = records.astype(object).where(pd.notna(records), None)

    return {
        "total_records": len(df),
        "returned_records": len(records),
        "predictions": records.to_dict(orient="records")
    }


@router.get("/predictions/summary")
def prediction_summary():
    df = load_predictions()

    risk_column = next(
        (col for col in ["risk_level", "risk_category"]
         if col in df.columns),
        None
    )

    probability_column = next(
        (col for col in ["shortage_probability", "probability"]
         if col in df.columns),
        None
    )

    summary = {
        "total_predictions": len(df),
        "columns": df.columns.tolist()
    }

    if risk_column:
        summary["risk_distribution"] = (
            df[risk_column].value_counts().to_dict()
        )

    if probability_column:
        summary["average_shortage_probability"] = round(
            float(df[probability_column].mean()), 4
        )

    return summary
