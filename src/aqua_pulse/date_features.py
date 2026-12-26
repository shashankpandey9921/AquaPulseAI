
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/aquapulse_cleaned.csv")

# Convert date into datetime format
df["date"] = pd.to_datetime(df["date"])

# -----------------------------------------
# FEATURE 1: YEAR
# -----------------------------------------

df["year"] = df["date"].dt.year

# -----------------------------------------
# FEATURE 2: DAY OF MONTH
# -----------------------------------------

df["day_of_month"] = df["date"].dt.day

# -----------------------------------------
# FEATURE 3: DAY OF WEEK
# Monday = 0, Sunday = 6
# -----------------------------------------

df["day_of_week"] = df["date"].dt.day_of_week

# -----------------------------------------
# FEATURE 4: WEEKEND INDICATOR
# -----------------------------------------

df["is_weekend"] = (
    df["day_of_week"] >= 5
).astype(int)

# -----------------------------------------
# FEATURE 5: QUARTER
# -----------------------------------------

df["quarter"] = df["date"].dt.quarter

# -----------------------------------------
# VALIDATE EXISTING MONTH
# -----------------------------------------

df["month_validation"] = (
    df["month"] == df["date"].dt.month
)

# -----------------------------------------
# RESULTS
# -----------------------------------------

print("=" * 60)
print("AQUAPULSE AI - DATE FEATURE ENGINEERING")
print("=" * 60)

print("\nYEAR DISTRIBUTION:")
print(df["year"].value_counts().sort_index())

print("\nDAY OF WEEK DISTRIBUTION:")
print(df["day_of_week"].value_counts().sort_index())

print("\nWEEKEND DISTRIBUTION:")
print(df["is_weekend"].value_counts())

print("\nQUARTER DISTRIBUTION:")
print(df["quarter"].value_counts().sort_index())

print("\nMONTH VALIDATION:")
print(df["month_validation"].value_counts())

print("\nSAMPLE RECORDS:")
print(
    df[
        [
            "date",
            "year",
            "day_of_month",
            "day_of_week",
            "is_weekend",
            "quarter"
        ]
    ].head(10).to_string(index=False)
)

print("\nMISSING VALUES:")
print(
    df[
        [
            "year",
            "day_of_month",
            "day_of_week",
            "is_weekend",
            "quarter"
        ]
    ].isnull().sum()
)

print("\nDATE FEATURE ENGINEERING COMPLETED!")
