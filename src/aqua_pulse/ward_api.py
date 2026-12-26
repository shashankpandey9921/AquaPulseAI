
from pathlib import Path

import pandas as pd
from fastapi import APIRouter, HTTPException, Query

router = APIRouter()

ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "data/processed/geospatial_shortage_analysis.csv"


def load_ward_data():
    if not DATA_FILE.exists():
        raise HTTPException(
            status_code=404,
            detail="Ward analysis dataset not found."
        )

    return pd.read_csv(DATA_FILE)


def format_records(df):
    return df.astype(object).where(
        pd.notna(df), None
    ).to_dict(orient="records")


@router.get("/wards")
def get_all_wards():
    df = load_ward_data()

    return {
        "total_wards": len(df),
        "wards": format_records(df)
    }


@router.get("/wards/high-risk")
def get_high_risk_wards():
    df = load_ward_data()
    result = df[df["shortage_percentage"] >= 70]

    return {
        "risk_level": "High",
        "total_wards": len(result),
        "wards": format_records(result)
    }


@router.get("/wards/medium-risk")
def get_medium_risk_wards():
    df = load_ward_data()
    result = df[
        (df["shortage_percentage"] >= 50) &
        (df["shortage_percentage"] < 70)
    ]

    return {
        "risk_level": "Medium",
        "total_wards": len(result),
        "wards": format_records(result)
    }


@router.get("/wards/low-risk")
def get_low_risk_wards():
    df = load_ward_data()
    result = df[df["shortage_percentage"] < 50]

    return {
        "risk_level": "Low",
        "total_wards": len(result),
        "wards": format_records(result)
    }


@router.get("/wards/filter")
def filter_wards(
    min_shortage: float = Query(default=0, ge=0, le=100),
    max_shortage: float = Query(default=100, ge=0, le=100)
):
    if min_shortage > max_shortage:
        raise HTTPException(
            status_code=400,
            detail="Minimum shortage cannot exceed maximum shortage."
        )

    df = load_ward_data()

    result = df[
        (df["shortage_percentage"] >= min_shortage) &
        (df["shortage_percentage"] <= max_shortage)
    ]

    return {
        "minimum_shortage": min_shortage,
        "maximum_shortage": max_shortage,
        "total_wards": len(result),
        "wards": format_records(result)
    }


@router.get("/wards/search")
def search_ward(
    ward_name: str = Query(..., min_length=1)
):
    df = load_ward_data()

    result = df[
        df["ward"].str.lower() == ward_name.strip().lower()
    ]

    if result.empty:
        raise HTTPException(
            status_code=404,
            detail="Ward not found."
        )

    return format_records(result)
