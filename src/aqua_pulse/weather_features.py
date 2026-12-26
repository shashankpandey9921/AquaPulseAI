
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/aquapulse_cleaned.csv")

# -----------------------------------------
# FEATURE 1: RAINFALL CATEGORY
# -----------------------------------------

df["rainfall_category"] = pd.qcut(
    df["rainfall_mm"].rank(method="first"),
    q=3,
    labels=["Low", "Moderate", "High"]
)

# -----------------------------------------
# FEATURE 2: TEMPERATURE CATEGORY
# -----------------------------------------

df["temperature_category"] = pd.qcut(
    df["temperature_c"].rank(method="first"),
    q=3,
    labels=["Low", "Moderate", "High"]
)

# -----------------------------------------
# FEATURE 3: HUMIDITY CATEGORY
# -----------------------------------------

df["humidity_category"] = pd.qcut(
    df["humidity"].rank(method="first"),
    q=3,
    labels=["Low", "Moderate", "High"]
)

# -----------------------------------------
# FEATURE 4: TEMPERATURE-HUMIDITY
# INTERACTION
# -----------------------------------------

df["temperature_humidity_interaction"] = (
    df["temperature_c"] * df["humidity"] / 100
)

# -----------------------------------------
# RESULTS
# -----------------------------------------

print("=" * 60)
print("AQUAPULSE AI - WEATHER FEATURE ENGINEERING")
print("=" * 60)

print("\nRAINFALL CATEGORY:")
print(df["rainfall_category"].value_counts())

print("\nTEMPERATURE CATEGORY:")
print(df["temperature_category"].value_counts())

print("\nHUMIDITY CATEGORY:")
print(df["humidity_category"].value_counts())

print("\nTEMPERATURE-HUMIDITY INTERACTION:")
print(
    df["temperature_humidity_interaction"]
    .describe()
    .round(2)
)

print("\nSAMPLE RECORDS:")
print(
    df[
        [
            "rainfall_mm",
            "rainfall_category",
            "temperature_c",
            "temperature_category",
            "humidity",
            "humidity_category",
            "temperature_humidity_interaction"
        ]
    ].head(10).to_string(index=False)
)

print("\nMISSING VALUES:")
print(
    df[
        [
            "rainfall_category",
            "temperature_category",
            "humidity_category",
            "temperature_humidity_interaction"
        ]
    ].isnull().sum()
)

print("\nWEATHER FEATURE ENGINEERING COMPLETED!")
