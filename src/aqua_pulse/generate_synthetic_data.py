
import os
import pandas as pd
import numpy as np

# ==========================================
# AQUAPULSE AI - DATASET CONFIGURATION
# ==========================================

np.random.seed(42)

TOTAL_WARDS = 40
RECORDS_PER_WARD = 500

START_DATE = "2024-01-01"
END_DATE = "2026-12-31"

WATER_PER_PERSON = 135

wards = [
    f"Ward_{i:02d}"
    for i in range(1, TOTAL_WARDS + 1)
]

dates = pd.date_range(
    start=START_DATE,
    end=END_DATE,
    freq="D"
)

print("AQUAPULSE AI - SYNTHETIC DATA GENERATION")
print("Total wards:", TOTAL_WARDS)
print("Available dates:", len(dates))


# ==========================================
# SEASONAL FACTORS
# ==========================================

def get_season(month):

    if month in [12, 1, 2]:
        return "Winter"

    elif month in [3, 4, 5]:
        return "Summer"

    elif month in [6, 7, 8, 9]:
        return "Monsoon"

    return "Post-Monsoon"


def get_temperature_mean(month):

    if month in [3, 4, 5]:
        return 34

    elif month in [6, 7, 8, 9]:
        return 29

    elif month in [10, 11]:
        return 28

    return 23


# ==========================================
# GENERATE WARD POPULATIONS
# ==========================================

ward_population = {
    ward: np.random.randint(8000, 25000)
    for ward in wards
}

ward_capacity = {
    ward: np.random.uniform(0.90, 1.15)
    for ward in wards
}


# ==========================================
# GENERATE DAILY CONDITIONS
# ==========================================

all_records = []

for ward in wards:

    population = ward_population[ward]
    capacity = ward_capacity[ward]

    # Persistent supply disruption state
    disruption = 0

    for date in dates:

        month = date.month
        season = get_season(month)

        # ----------------------------------
        # 1. Supply disruption persistence
        # ----------------------------------

        random_value = np.random.random()

        if disruption == 1:

            if random_value < 0.94:
                disruption = 1
            else:
                disruption = 0

        else:

            if random_value < 0.025:
                disruption = 1

        disruption_factor = (
            0.72 if disruption == 1 else 1.0
        )

        # ----------------------------------
        # 2. Weather generation
        # ----------------------------------

        temperature = np.random.normal(
            loc=get_temperature_mean(month),
            scale=3.5
        )

        temperature = np.clip(
            temperature, 15, 45
        )

        if season == "Monsoon":
            rainfall = np.random.gamma(2.5, 15)
        elif season == "Post-Monsoon":
            rainfall = np.random.gamma(1.5, 8)
        else:
            rainfall = np.random.gamma(1.0, 3)

        humidity_mean = (
            82 if season == "Monsoon"
            else 65
        )

        humidity = np.random.normal(
            loc=humidity_mean,
            scale=10
        )

        humidity = np.clip(humidity, 20, 100)

        # ----------------------------------
        # 3. Seasonal demand variation
        # ----------------------------------

        if season == "Summer":
            seasonal_demand = 1.10

        elif season == "Monsoon":
            seasonal_demand = 0.98

        elif season == "Winter":
            seasonal_demand = 0.96

        else:
            seasonal_demand = 1.0

        temperature_factor = (
            1 + (temperature - 29) * 0.006
        )

        demand_noise = np.random.normal(
            1.0, 0.04
        )

        water_demand = (
            population
            * WATER_PER_PERSON
            * seasonal_demand
            * temperature_factor
            * demand_noise
        )

        water_demand = max(
            0, int(round(water_demand))
        )

        # ----------------------------------
        # 4. Seasonal supply variation
        # ----------------------------------

        if season == "Monsoon":
            seasonal_supply = 1.05

        elif season == "Summer":
            seasonal_supply = 0.94

        else:
            seasonal_supply = 1.0

        supply_noise = np.random.normal(
            1.0, 0.05
        )

        supply_hours = (
            10.0
            * capacity
            * seasonal_supply
            * disruption_factor
            * supply_noise
        )

        supply_hours = np.clip(
            supply_hours, 3, 12
        )

        # ----------------------------------
        # 5. Water availability
        # ----------------------------------

        availability_noise = np.random.normal(
            1.0, 0.04
        )

        water_available = (
            population
            * WATER_PER_PERSON
            * (supply_hours / 10)
            * availability_noise
        )

        water_available = max(
            0, int(round(water_available))
        )

        # ----------------------------------
        # 6. Shortage calculations
        # ----------------------------------

        supply_demand_gap = (
            water_demand - water_available
        )

        supply_demand_ratio = (
            water_available / water_demand
            if water_demand > 0
            else np.nan
        )

        shortage_status = (
            "Shortage"
            if supply_demand_gap > 0
            else "Sufficient"
        )

        # ----------------------------------
        # 7. Store record
        # ----------------------------------

        all_records.append({

            "ward": ward,
            "date": date,
            "population": population,

            "water_demand_litres": water_demand,
            "daily_supply_hours": round(supply_hours, 2),

            "rainfall_mm": round(rainfall, 2),
            "temperature_c": round(temperature, 2),
            "humidity": round(humidity, 2),

            "water_available_litres": water_available,
            "supply_demand_ratio": round(
                supply_demand_ratio, 3
            ),
            "supply_demand_gap": supply_demand_gap,

            "shortage_status": shortage_status,

            "month": month,
            "season": season

        })


# ==========================================
# CREATE DAILY DATAFRAME
# ==========================================

daily_df = pd.DataFrame(all_records)

print("\nDaily dataset generated:", daily_df.shape)


# ==========================================
# SAMPLE 500 UNIQUE DATES PER WARD
# ==========================================

sampled_records = []

for ward in wards:

    ward_data = daily_df[
        daily_df["ward"] == ward
    ]

    sampled = ward_data.sample(
        n=RECORDS_PER_WARD,
        replace=False,
        random_state=42
    )

    sampled_records.append(sampled)

df = pd.concat(
    sampled_records,
    ignore_index=True
)

df = df.sort_values(
    ["ward", "date"]
).reset_index(drop=True)


# ==========================================
# INTRODUCE DATA QUALITY IMPERFECTIONS
# ==========================================

# Missing rainfall values: 2%
missing_rain = df.sample(
    frac=0.02,
    random_state=10
).index

df.loc[missing_rain, "rainfall_mm"] = np.nan


# Missing humidity values: 1%
missing_humidity = df.sample(
    frac=0.01,
    random_state=20
).index

df.loc[missing_humidity, "humidity"] = np.nan


# Missing temperature values: 1%
missing_temp = df.sample(
    frac=0.01,
    random_state=30
).index

df.loc[missing_temp, "temperature_c"] = np.nan


# Introduce duplicate records: 0.5%
duplicate_rows = df.sample(
    frac=0.005,
    random_state=40
)

df = pd.concat(
    [df, duplicate_rows],
    ignore_index=True
)

df["data_type"] = "Synthetic"


# ==========================================
# FINAL DATASET VALIDATION
# ==========================================

print("\n" + "=" * 55)
print("AQUAPULSE AI - DATASET SUMMARY")
print("=" * 55)

print("\nDataset shape:", df.shape)

print("\nWard count:", df["ward"].nunique())

print("\nDate range:")
print("Start:", df["date"].min())
print("End:", df["date"].max())

print("\nShortage distribution:")
print(df["shortage_status"].value_counts())

print("\nShortage percentages:")
print(
    df["shortage_status"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())


# ==========================================
# SAVE RAW DATASET
# ==========================================

output_path = (
    "data/raw/aquapulse_synthetic_raw.csv"
)

os.makedirs(
    os.path.dirname(output_path),
    exist_ok=True
)

df.to_csv(
    output_path,
    index=False
)

print("\nRAW DATASET SAVED SUCCESSFULLY!")

print("File:", output_path)

print("\nFinal shape:", df.shape)

print("\nFirst five records:")
print(df.head())
