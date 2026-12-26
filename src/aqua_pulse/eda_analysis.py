import pandas as pd
import numpy as np

# ==========================================
# AQUAPULSE AI - LEVEL 4: EDA
# STEP 1: DATASET INSPECTION
# ==========================================

print("=" * 60)
print("AQUAPULSE AI - EXPLORATORY DATA ANALYSIS")
print("STEP 1: DATASET INSPECTION")
print("=" * 60)

# 1. Load cleaned dataset
df = pd.read_csv(
    "data/processed/aquapulse_cleaned.csv",
    parse_dates=["date"]
)

# 2. Dataset dimensions
print("\n1. DATASET SHAPE")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 3. Column information
print("\n2. COLUMN INFORMATION")
print(df.info())

# 4. First five records
print("\n3. FIRST FIVE RECORDS")
print(df.head())

# 5. Last five records
print("\n4. LAST FIVE RECORDS")
print(df.tail())

# 6. Missing values
print("\n5. MISSING VALUES")
print(df.isnull().sum())

# 7. Duplicate records
print("\n6. DUPLICATE RECORDS")
print(df.duplicated().sum())

# 8. Unique wards
print("\n7. UNIQUE WARDS")
print(df["ward"].nunique())

# 9. Date range
print("\n8. DATE RANGE")
print("Start:", df["date"].min())
print("End:", df["date"].max())

# 10. Data types
print("\n9. DATA TYPES")
print(df.dtypes)

print("\n" + "=" * 60)
print("STEP 1 COMPLETED")
print("=" * 60)

# ==========================================
# STEP 2: DESCRIPTIVE STATISTICAL ANALYSIS
# ==========================================

print("\n" + "=" * 60)
print("STEP 2: DESCRIPTIVE STATISTICAL ANALYSIS")
print("=" * 60)

# 1. Select numerical columns
numeric_df = df.select_dtypes(include=np.number)

# 2. Basic statistical summary
print("\n1. COMPLETE STATISTICAL SUMMARY")
print(numeric_df.describe().round(2))

# 3. Mean
print("\n2. MEAN")
print(numeric_df.mean().round(2))

# 4. Median
print("\n3. MEDIAN")
print(numeric_df.median().round(2))

# 5. Mode
print("\n4. MODE")
print(numeric_df.mode().iloc[0])

# 6. Standard deviation
print("\n5. STANDARD DEVIATION")
print(numeric_df.std().round(2))

# 7. Variance
print("\n6. VARIANCE")
print(numeric_df.var().round(2))

# 8. Skewness
print("\n7. SKEWNESS")
print(numeric_df.skew().round(3))

# 9. Kurtosis
print("\n8. KURTOSIS")
print(numeric_df.kurtosis().round(3))

# 10. Important water variables
water_columns = [
    "population",
    "water_demand_litres",
    "water_available_litres",
    "supply_demand_gap",
    "supply_demand_ratio"
]

print("\n9. WATER VARIABLES SUMMARY")
print(df[water_columns].describe().round(2))

# 11. Save statistical report
df[numeric_df.columns].describe().round(2).to_csv(
    "reports/eda_descriptive_statistics.csv"
)

print("\nStatistical report saved:")
print("reports/eda_descriptive_statistics.csv")

print("\nSTEP 2 COMPLETED!")
# ==========================================
# STEP 3: UNIVARIATE ANALYSIS
# ==========================================

import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

print("\n" + "=" * 60)
print("STEP 3: UNIVARIATE ANALYSIS")
print("=" * 60)

# Create output folder
Path("reports/eda_plots").mkdir(
    parents=True,
    exist_ok=True
)

sns.set_theme(style="whitegrid")

# Numerical variables
columns = [
    "population",
    "water_demand_litres",
    "water_available_litres",
    "daily_supply_hours",
    "rainfall_mm",
    "temperature_c",
    "humidity"
]

# Generate individual histograms
for column in columns:

    plt.figure(figsize=(9, 5))

    sns.histplot(
        data=df,
        x=column,
        kde=True,
        bins=30
    )

    plt.title(f"Distribution of {column}")
    plt.xlabel(column)
    plt.ylabel("Frequency")
    plt.tight_layout()

    plt.savefig(
        f"reports/eda_plots/{column}_distribution.png",
        dpi=300
    )

    plt.close()

    print(f"Saved: {column}_distribution.png")


# Categorical analysis: shortage status
plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="shortage_status"
)

plt.title("Shortage Status Distribution")
plt.xlabel("Water Supply Status")
plt.ylabel("Number of Records")
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/shortage_status_distribution.png",
    dpi=300
)

plt.close()

print("Saved: shortage_status_distribution.png")


print("\nTOTAL GRAPHS CREATED: 8")
print("Location: reports/eda_plots/")
print("\nSTEP 3 COMPLETED!")

# ==========================================
# STEP 4: WATER DEMAND ANALYSIS
# ==========================================

print("\n" + "=" * 60)
print("STEP 4: WATER DEMAND ANALYSIS")
print("=" * 60)

# 1. Basic demand statistics
print("\n1. WATER DEMAND STATISTICS")

print("Mean:", df["water_demand_litres"].mean())
print("Median:", df["water_demand_litres"].median())
print("Minimum:", df["water_demand_litres"].min())
print("Maximum:", df["water_demand_litres"].max())
print("Standard deviation:", df["water_demand_litres"].std())

# 2. Calculate demand per person
df["demand_per_person"] = (
    df["water_demand_litres"] / df["population"]
)

print("\n2. DEMAND PER PERSON")
print(df["demand_per_person"].describe().round(2))

# 3. Highest demand observations
print("\n3. TOP 10 HIGHEST DEMAND RECORDS")

top_demand = df.nlargest(
    10,
    "water_demand_litres"
)

print(
    top_demand[
        ["ward", "date", "population", "water_demand_litres"]
    ].to_string(index=False)
)

# 4. Lowest demand observations
print("\n4. TOP 10 LOWEST DEMAND RECORDS")

low_demand = df.nsmallest(
    10,
    "water_demand_litres"
)

print(
    low_demand[
        ["ward", "date", "population", "water_demand_litres"]
    ].to_string(index=False)
)

# 5. Demand by population group
df["population_group"] = pd.cut(
    df["population"],
    bins=[0, 12000, 18000, 22000, float("inf")],
    labels=["Low", "Medium", "High", "Very High"]
)

demand_by_population = df.groupby(
    "population_group",
    observed=True
)["water_demand_litres"].mean()

print("\n5. AVERAGE DEMAND BY POPULATION GROUP")
print(demand_by_population.round(2))

# 6. Demand histogram
plt.figure(figsize=(10, 5))

sns.histplot(
    data=df,
    x="water_demand_litres",
    kde=True,
    bins=40
)

plt.title("Water Demand Distribution")
plt.xlabel("Water Demand (Litres)")
plt.ylabel("Frequency")
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/water_demand_analysis.png",
    dpi=300
)

plt.close()

# 7. Population vs demand
plt.figure(figsize=(10, 5))

sns.scatterplot(
    data=df,
    x="population",
    y="water_demand_litres",
    alpha=0.4
)

plt.title("Population vs Water Demand")
plt.xlabel("Population")
plt.ylabel("Water Demand (Litres)")
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/population_vs_demand.png",
    dpi=300
)

plt.close()

# 8. Save demand analysis
demand_by_population.to_csv(
    "reports/demand_by_population_group.csv"
)

top_demand.to_csv(
    "reports/top_10_water_demand_records.csv",
    index=False
)

print("\nSTEP 4 COMPLETED!")

# ==========================================
# STEP 5: WARD-WISE WATER DEMAND ANALYSIS
# ==========================================

print("\n" + "=" * 60)
print("STEP 5: WARD-WISE WATER DEMAND ANALYSIS")
print("=" * 60)

# 1. Calculate ward-wise statistics
ward_demand = df.groupby("ward").agg(
    population=("population", "first"),
    average_demand=("water_demand_litres", "mean"),
    minimum_demand=("water_demand_litres", "min"),
    maximum_demand=("water_demand_litres", "max"),
    total_records=("water_demand_litres", "count"),
    average_demand_per_person=("demand_per_person", "mean")
).reset_index()

# 2. Rank wards by average demand
ward_demand = ward_demand.sort_values(
    "average_demand",
    ascending=False
)

ward_demand["demand_rank"] = range(
    1, len(ward_demand) + 1
)

print("\n1. TOP 10 HIGHEST DEMAND WARDS")
print(
    ward_demand[
        ["ward", "population", "average_demand", "demand_rank"]
    ].head(10).to_string(index=False)
)

print("\n2. TOP 10 LOWEST DEMAND WARDS")
print(
    ward_demand[
        ["ward", "population", "average_demand", "demand_rank"]
    ].tail(10).to_string(index=False)
)

# 3. Overall ward demand statistics
print("\n3. WARD DEMAND SUMMARY")
print(ward_demand["average_demand"].describe().round(2))

# 4. Save complete ward report
ward_demand.to_csv(
    "reports/ward_wise_demand_analysis.csv",
    index=False
)

# 5. Top 10 ward demand chart
top_wards = ward_demand.head(10).sort_values(
    "average_demand"
)

plt.figure(figsize=(11, 6))

sns.barplot(
    data=top_wards,
    x="average_demand",
    y="ward"
)

plt.title("Top 10 Wards by Average Water Demand")
plt.xlabel("Average Water Demand (Litres)")
plt.ylabel("Ward")
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/top_10_ward_demand.png",
    dpi=300
)

plt.close()

# 6. All 40 wards comparison
plt.figure(figsize=(15, 8))

sns.barplot(
    data=ward_demand.sort_values("average_demand"),
    x="average_demand",
    y="ward"
)

plt.title("Average Water Demand Across All 40 Wards")
plt.xlabel("Average Water Demand (Litres)")
plt.ylabel("Ward")
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/all_40_ward_demand.png",
    dpi=300
)

plt.close()

# 7. Population vs average ward demand
plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=ward_demand,
    x="population",
    y="average_demand",
    s=100
)

plt.title("Ward Population vs Average Water Demand")
plt.xlabel("Population")
plt.ylabel("Average Water Demand (Litres)")
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/ward_population_vs_demand.png",
    dpi=300
)

plt.close()

print("\nFILES SAVED:")
print("reports/ward_wise_demand_analysis.csv")
print("reports/eda_plots/top_10_ward_demand.png")
print("reports/eda_plots/all_40_ward_demand.png")
print("reports/eda_plots/ward_population_vs_demand.png")

print("\nSTEP 5 COMPLETED!")

# ==========================================
# STEP 6: WARD-WISE WATER AVAILABILITY
# ==========================================

print("\n" + "=" * 60)
print("STEP 6: WARD-WISE WATER AVAILABILITY ANALYSIS")
print("=" * 60)

# 1. Calculate ward-wise water availability
ward_supply = df.groupby("ward").agg(
    population=("population", "first"),
    average_demand=("water_demand_litres", "mean"),
    average_available=("water_available_litres", "mean"),
    minimum_available=("water_available_litres", "min"),
    maximum_available=("water_available_litres", "max"),
    average_gap=("supply_demand_gap", "mean"),
    average_supply_hours=("daily_supply_hours", "mean"),
    total_records=("water_available_litres", "count")
).reset_index()

# 2. Calculate availability percentage
ward_supply["availability_percentage"] = (
    ward_supply["average_available"]
    / ward_supply["average_demand"]
) * 100

# 3. Rank wards by average water availability
ward_supply = ward_supply.sort_values(
    "average_available",
    ascending=False
)

ward_supply["availability_rank"] = range(
    1, len(ward_supply) + 1
)

# 4. Display top 10
print("\n1. TOP 10 HIGHEST WATER AVAILABILITY WARDS")

print(
    ward_supply[
        ["ward", "average_available",
         "average_demand", "availability_percentage"]
    ].head(10).round(2).to_string(index=False)
)

# 5. Display bottom 10
print("\n2. TOP 10 LOWEST WATER AVAILABILITY WARDS")

print(
    ward_supply[
        ["ward", "average_available",
         "average_demand", "availability_percentage"]
    ].tail(10).round(2).to_string(index=False)
)

# 6. Largest average supply-demand gaps
print("\n3. TOP 10 WARDS WITH LARGEST AVERAGE SHORTAGE GAPS")

print(
    ward_supply.sort_values(
        "average_gap", ascending=False
    )[
        ["ward", "average_gap", "average_demand",
         "average_available"]
    ].head(10).round(2).to_string(index=False)
)

# 7. Summary
print("\n4. WATER AVAILABILITY SUMMARY")

print(
    ward_supply[
        ["average_available", "average_demand",
         "average_gap", "availability_percentage"]
    ].describe().round(2)
)

# 8. Save report
ward_supply.to_csv(
    "reports/ward_wise_water_availability.csv",
    index=False
)

# 9. Top 10 availability chart
top_supply = ward_supply.head(10).sort_values(
    "average_available"
)

plt.figure(figsize=(11, 6))

sns.barplot(
    data=top_supply,
    x="average_available",
    y="ward"
)

plt.title("Top 10 Wards by Average Water Availability")
plt.xlabel("Average Water Available (Litres)")
plt.ylabel("Ward")
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/top_10_ward_availability.png",
    dpi=300
)

plt.close()

# 10. Compare demand and availability
comparison = ward_supply.melt(
    id_vars="ward",
    value_vars=["average_demand", "average_available"],
    var_name="water_measure",
    value_name="average_litres"
)

plt.figure(figsize=(16, 8))

sns.barplot(
    data=comparison,
    x="ward",
    y="average_litres",
    hue="water_measure"
)

plt.title("Water Demand vs Availability Across Wards")
plt.xlabel("Ward")
plt.ylabel("Average Water (Litres)")
plt.xticks(rotation=90)
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/ward_demand_vs_availability.png",
    dpi=300
)

plt.close()

# 11. Average supply-demand gap chart
gap_data = ward_supply.sort_values("average_gap")

plt.figure(figsize=(15, 8))

sns.barplot(
    data=gap_data,
    x="average_gap",
    y="ward"
)

plt.title("Average Supply-Demand Gap Across Wards")
plt.xlabel("Average Gap (Litres)")
plt.ylabel("Ward")
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/ward_supply_demand_gap.png",
    dpi=300
)

plt.close()

print("\nFILES SAVED:")
print("reports/ward_wise_water_availability.csv")
print("reports/eda_plots/top_10_ward_availability.png")
print("reports/eda_plots/ward_demand_vs_availability.png")
print("reports/eda_plots/ward_supply_demand_gap.png")

print("\nSTEP 6 COMPLETED!")


# ==========================================
# STEP 7: SHORTAGE VS SUFFICIENT ANALYSIS
# ==========================================

print("\n" + "=" * 60)
print("STEP 7: SHORTAGE VS SUFFICIENT ANALYSIS")
print("=" * 60)

# 1. Overall shortage distribution
status_counts = df["shortage_status"].value_counts()

print("\n1. OVERALL SHORTAGE DISTRIBUTION")
print(status_counts)

total_records = len(df)

shortage_count = (df["shortage_status"] == "Shortage").sum()
sufficient_count = (df["shortage_status"] == "Sufficient").sum()

shortage_percentage = shortage_count / total_records * 100
sufficient_percentage = sufficient_count / total_records * 100

print("\n2. OVERALL PERCENTAGES")
print(f"Shortage: {shortage_percentage:.2f}%")
print(f"Sufficient: {sufficient_percentage:.2f}%")

# 2. Ward-wise shortage analysis
ward_shortage = df.groupby("ward").agg(
    total_records=("shortage_status", "count"),
    shortage_days=("shortage_status",
                   lambda x: (x == "Shortage").sum()),
    sufficient_days=("shortage_status",
                     lambda x: (x == "Sufficient").sum()),
    average_demand=("water_demand_litres", "mean"),
    average_available=("water_available_litres", "mean"),
    average_gap=("supply_demand_gap", "mean")
).reset_index()

# 3. Calculate percentages
ward_shortage["shortage_percentage"] = (
    ward_shortage["shortage_days"]
    / ward_shortage["total_records"]
) * 100

ward_shortage["sufficient_percentage"] = (
    ward_shortage["sufficient_days"]
    / ward_shortage["total_records"]
) * 100

# 4. Rank wards by shortage percentage
ward_shortage = ward_shortage.sort_values(
    "shortage_percentage",
    ascending=False
)

ward_shortage["shortage_rank"] = range(
    1, len(ward_shortage) + 1
)

print("\n3. TOP 10 WARDS BY SHORTAGE PERCENTAGE")

print(
    ward_shortage[
        ["ward", "shortage_days", "total_records",
         "shortage_percentage", "average_gap"]
    ].head(10).round(2).to_string(index=False)
)

print("\n4. TOP 10 WARDS BY SUFFICIENT PERCENTAGE")

print(
    ward_shortage.sort_values(
        "sufficient_percentage", ascending=False
    )[
        ["ward", "sufficient_days", "total_records",
         "sufficient_percentage"]
    ].head(10).round(2).to_string(index=False)
)

# 5. Save complete report
ward_shortage.to_csv(
    "reports/ward_wise_shortage_analysis.csv",
    index=False
)

# 6. Shortage vs sufficient bar chart
plt.figure(figsize=(9, 6))

sns.countplot(
    data=df,
    x="shortage_status"
)

plt.title("Overall Shortage vs Sufficient Records")
plt.xlabel("Water Status")
plt.ylabel("Number of Records")
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/shortage_vs_sufficient.png",
    dpi=300
)

plt.close()

# 7. Shortage percentage across all wards
plt.figure(figsize=(15, 8))

sns.barplot(
    data=ward_shortage.sort_values("shortage_percentage"),
    x="shortage_percentage",
    y="ward"
)

plt.title("Shortage Percentage Across All 40 Wards")
plt.xlabel("Shortage Percentage")
plt.ylabel("Ward")
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/ward_shortage_percentage.png",
    dpi=300
)

plt.close()

# 8. Average shortage gap across wards
gap_data = ward_shortage.sort_values("average_gap")

plt.figure(figsize=(15, 8))

sns.barplot(
    data=gap_data,
    x="average_gap",
    y="ward"
)

plt.title("Average Supply-Demand Gap Across Wards")
plt.xlabel("Average Gap (Litres)")
plt.ylabel("Ward")
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/ward_average_shortage_gap.png",
    dpi=300
)

plt.close()

# 9. Save summary
summary = pd.DataFrame({
    "metric": [
        "Total Records",
        "Shortage Records",
        "Sufficient Records",
        "Shortage Percentage",
        "Sufficient Percentage"
    ],
    "value": [
        total_records,
        shortage_count,
        sufficient_count,
        round(shortage_percentage, 2),
        round(sufficient_percentage, 2)
    ]
})

summary.to_csv(
    "reports/shortage_summary.csv",
    index=False
)

print("\nFILES SAVED:")
print("reports/ward_wise_shortage_analysis.csv")
print("reports/shortage_summary.csv")
print("reports/eda_plots/shortage_vs_sufficient.png")
print("reports/eda_plots/ward_shortage_percentage.png")
print("reports/eda_plots/ward_average_shortage_gap.png")

print("\nSTEP 7 COMPLETED!")

# ==========================================
# STEP 8: MONTHLY WATER DEMAND ANALYSIS
# ==========================================

print("\n" + "=" * 60)
print("STEP 8: MONTHLY WATER DEMAND ANALYSIS")
print("=" * 60)

# 1. Monthly analysis
monthly_analysis = df.groupby("month").agg(
    average_demand=("water_demand_litres", "mean"),
    average_available=("water_available_litres", "mean"),
    average_gap=("supply_demand_gap", "mean"),
    average_supply_hours=("daily_supply_hours", "mean"),
    total_records=("water_demand_litres", "count"),
    shortage_records=("shortage_status",
                       lambda x: (x == "Shortage").sum())
).reset_index()

# 2. Calculate shortage percentage
monthly_analysis["shortage_percentage"] = (
    monthly_analysis["shortage_records"]
    / monthly_analysis["total_records"]
) * 100

# 3. Add month names
month_names = {
    1: "January", 2: "February", 3: "March",
    4: "April", 5: "May", 6: "June",
    7: "July", 8: "August", 9: "September",
    10: "October", 11: "November", 12: "December"
}

monthly_analysis["month_name"] = (
    monthly_analysis["month"].map(month_names)
)

print("\n1. MONTHLY WATER DEMAND")
print(
    monthly_analysis[
        ["month_name", "average_demand",
         "average_available", "shortage_percentage"]
    ].round(2).to_string(index=False)
)

# 4. Highest and lowest demand months
highest_month = monthly_analysis.loc[
    monthly_analysis["average_demand"].idxmax()
]

lowest_month = monthly_analysis.loc[
    monthly_analysis["average_demand"].idxmin()
]

print("\n2. HIGHEST DEMAND MONTH")
print(
    highest_month[
        ["month_name", "average_demand"]
    ].to_string()
)

print("\n3. LOWEST DEMAND MONTH")
print(
    lowest_month[
        ["month_name", "average_demand"]
    ].to_string()
)

# 5. Year-wise demand analysis
df["year"] = df["date"].dt.year

yearly_analysis = df.groupby("year").agg(
    average_demand=("water_demand_litres", "mean"),
    average_available=("water_available_litres", "mean"),
    average_gap=("supply_demand_gap", "mean"),
    total_records=("water_demand_litres", "count")
).reset_index()

print("\n4. YEAR-WISE WATER ANALYSIS")
print(yearly_analysis.round(2).to_string(index=False))

# 6. Save monthly and yearly reports
monthly_analysis.to_csv(
    "reports/monthly_water_analysis.csv",
    index=False
)

yearly_analysis.to_csv(
    "reports/yearly_water_analysis.csv",
    index=False
)

# 7. Monthly demand chart
plt.figure(figsize=(12, 6))

sns.lineplot(
    data=monthly_analysis,
    x="month_name",
    y="average_demand",
    marker="o"
)

plt.title("Average Monthly Water Demand")
plt.xlabel("Month")
plt.ylabel("Average Demand (Litres)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/monthly_water_demand.png",
    dpi=300
)

plt.close()

# 8. Monthly availability chart
plt.figure(figsize=(12, 6))

sns.lineplot(
    data=monthly_analysis,
    x="month_name",
    y="average_available",
    marker="o"
)

plt.title("Average Monthly Water Availability")
plt.xlabel("Month")
plt.ylabel("Average Availability (Litres)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/monthly_water_availability.png",
    dpi=300
)

plt.close()

# 9. Monthly shortage percentage chart
plt.figure(figsize=(12, 6))

sns.barplot(
    data=monthly_analysis,
    x="month_name",
    y="shortage_percentage"
)

plt.title("Monthly Water Shortage Percentage")
plt.xlabel("Month")
plt.ylabel("Shortage Percentage")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/monthly_shortage_percentage.png",
    dpi=300
)

plt.close()

# 10. Year-wise demand comparison
plt.figure(figsize=(10, 6))

sns.barplot(
    data=yearly_analysis,
    x="year",
    y="average_demand"
)

plt.title("Average Water Demand by Year")
plt.xlabel("Year")
plt.ylabel("Average Demand (Litres)")
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/yearly_water_demand.png",
    dpi=300
)

plt.close()

print("\nFILES SAVED:")
print("reports/monthly_water_analysis.csv")
print("reports/yearly_water_analysis.csv")
print("reports/eda_plots/monthly_water_demand.png")
print("reports/eda_plots/monthly_water_availability.png")
print("reports/eda_plots/monthly_shortage_percentage.png")
print("reports/eda_plots/yearly_water_demand.png")

print("\nSTEP 8 COMPLETED!")


# ==========================================
# STEP 9: SEASONAL WATER ANALYSIS
# ==========================================

print("\n" + "=" * 60)
print("STEP 9: SEASONAL WATER ANALYSIS")
print("=" * 60)

# 1. Correct seasonal mapping for India

season_mapping = {
    12: "Winter",
    1: "Winter",
    2: "Winter",
    3: "Summer",
    4: "Summer",
    5: "Summer",
    6: "Monsoon",
    7: "Monsoon",
    8: "Monsoon",
    9: "Monsoon",
    10: "Post-Monsoon",
    11: "Post-Monsoon"
}

# Generate expected season from date
df["expected_season"] = df["date"].dt.month.map(season_mapping)

# 2. Validate existing season labels

season_mismatches = (
    df["season"] != df["expected_season"]
).sum()

print("\n1. SEASON VALIDATION")
print("Total records:", len(df))
print("Season mismatches:", season_mismatches)

if season_mismatches == 0:
    print("SUCCESS: All season labels are correct!")
else:
    print("WARNING: Season labels require investigation.")

# Stop if season labels are incorrect
if season_mismatches > 0:
    raise ValueError(
        "Season validation failed. Check the dataset season labels."
    )

# 3. Define season order

season_order = [
    "Winter",
    "Summer",
    "Monsoon",
    "Post-Monsoon"
]

# 4. Seasonal aggregation

seasonal_analysis = df.groupby("season").agg(
    average_demand=("water_demand_litres", "mean"),
    average_available=("water_available_litres", "mean"),
    average_gap=("supply_demand_gap", "mean"),
    average_supply_hours=("daily_supply_hours", "mean"),
    average_rainfall=("rainfall_mm", "mean"),
    total_records=("water_demand_litres", "count"),
    shortage_records=(
        "shortage_status",
        lambda x: (x == "Shortage").sum()
    )
).reindex(season_order).reset_index()

# 5. Calculate shortage percentage

seasonal_analysis["shortage_percentage"] = (
    seasonal_analysis["shortage_records"]
    / seasonal_analysis["total_records"]
) * 100

print("\n2. SEASONAL WATER ANALYSIS")

print(
    seasonal_analysis.round(2).to_string(index=False)
)

# 6. Highest and lowest demand seasons

highest_season = seasonal_analysis.loc[
    seasonal_analysis["average_demand"].idxmax()
]

lowest_season = seasonal_analysis.loc[
    seasonal_analysis["average_demand"].idxmin()
]

print("\n3. HIGHEST DEMAND SEASON")

print(
    highest_season[
        ["season", "average_demand"]
    ].to_string()
)

print("\n4. LOWEST DEMAND SEASON")

print(
    lowest_season[
        ["season", "average_demand"]
    ].to_string()
)

# 7. Season with largest average supply-demand gap

largest_gap_season = seasonal_analysis.loc[
    seasonal_analysis["average_gap"].idxmax()
]

print("\n5. LARGEST AVERAGE SUPPLY-DEMAND GAP")

print(
    largest_gap_season[
        ["season", "average_gap"]
    ].to_string()
)

# 8. Verify total seasonal records

print("\n6. RECORD COUNT VALIDATION")

print("Total dataset records:", len(df))
print(
    "Total seasonal records:",
    seasonal_analysis["total_records"].sum()
)

assert (
    seasonal_analysis["total_records"].sum() == len(df)
), "Seasonal record count validation failed!"

assert len(seasonal_analysis) == 4, (
    "Expected exactly four seasons."
)

print("SUCCESS: All seasonal records accounted for.")

# 9. Save seasonal CSV report

seasonal_analysis.to_csv(
    "reports/seasonal_water_analysis.csv",
    index=False
)

# 10. Seasonal water demand chart

plt.figure(figsize=(9, 6))

sns.barplot(
    data=seasonal_analysis,
    x="season",
    y="average_demand",
    order=season_order
)

plt.title("Average Water Demand by Season")
plt.xlabel("Season")
plt.ylabel("Average Demand (Litres)")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/seasonal_water_demand.png",
    dpi=300
)

plt.close()

# 11. Seasonal demand vs availability chart

seasonal_comparison = seasonal_analysis.melt(
    id_vars="season",
    value_vars=[
        "average_demand",
        "average_available"
    ],
    var_name="water_metric",
    value_name="average_litres"
)

plt.figure(figsize=(10, 6))

sns.barplot(
    data=seasonal_comparison,
    x="season",
    y="average_litres",
    hue="water_metric",
    order=season_order
)

plt.title("Seasonal Water Demand vs Availability")
plt.xlabel("Season")
plt.ylabel("Average Litres")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/seasonal_demand_vs_availability.png",
    dpi=300
)

plt.close()

# 12. Seasonal shortage percentage chart

plt.figure(figsize=(9, 6))

sns.barplot(
    data=seasonal_analysis,
    x="season",
    y="shortage_percentage",
    order=season_order
)

plt.title("Water Shortage Percentage by Season")
plt.xlabel("Season")
plt.ylabel("Shortage Percentage (%)")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/seasonal_shortage_percentage.png",
    dpi=300
)

plt.close()

# 13. Seasonal rainfall chart

plt.figure(figsize=(9, 6))

sns.barplot(
    data=seasonal_analysis,
    x="season",
    y="average_rainfall",
    order=season_order
)

plt.title("Average Rainfall by Season")
plt.xlabel("Season")
plt.ylabel("Average Rainfall (mm)")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/seasonal_rainfall.png",
    dpi=300
)

plt.close()

# 14. Display saved files

print("\n7. FILES SAVED")

print("reports/seasonal_water_analysis.csv")

print("reports/eda_plots/seasonal_water_demand.png")

print(
    "reports/eda_plots/seasonal_demand_vs_availability.png"
)

print(
    "reports/eda_plots/seasonal_shortage_percentage.png"
)

print("reports/eda_plots/seasonal_rainfall.png")

print("\nSTEP 9 COMPLETED SUCCESSFULLY!")


# ============================================================
# STEP 10: CORRELATION AND RELATIONSHIP ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("STEP 10: CORRELATION AND RELATIONSHIP ANALYSIS")
print("=" * 60)

import seaborn as sns
import matplotlib.pyplot as plt

# 1. Select numerical columns
numerical_columns = [
    "population",
    "water_demand_litres",
    "daily_supply_hours",
    "rainfall_mm",
    "temperature_c",
    "humidity",
    "water_available_litres",
    "supply_demand_ratio",
    "supply_demand_gap"
]

correlation_data = df[numerical_columns]

# 2. Validate data
print("\n1. MISSING VALUE CHECK")
print(correlation_data.isnull().sum())

assert correlation_data.isnull().sum().sum() == 0, \
    "Missing values detected!"

# 3. Calculate correlation matrix
correlation_matrix = correlation_data.corr(method="pearson")

print("\n2. CORRELATION MATRIX")
print(correlation_matrix.round(3))

# 4. Save correlation matrix
correlation_matrix.to_csv(
    "reports/correlation_matrix.csv"
)

print("\nCorrelation matrix saved!")

# 5. Create correlation heatmap
plt.figure(figsize=(14, 10))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("AquaPulse AI - Correlation Heatmap")
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/correlation_heatmap.png",
    dpi=300
)

plt.close()

print("Correlation heatmap saved!")

# 6. Create relationship plots
def save_relationship_plot(x, y, filename, title):

    plt.figure(figsize=(9, 6))

    sns.regplot(
        data=df,
        x=x,
        y=y,
        scatter_kws={"alpha": 0.25, "s": 15},
        line_kws={"color": "red"}
    )

    plt.title(title)
    plt.xlabel(x.replace("_", " ").title())
    plt.ylabel(y.replace("_", " ").title())

    plt.tight_layout()

    plt.savefig(
        f"reports/eda_plots/{filename}",
        dpi=300
    )

    plt.close()

    print(f"Saved: {filename}")


# 7. Generate six relationship plots
relationships = [
    (
        "population",
        "water_demand_litres",
        "population_vs_water_demand_correlation.png",
        "Population vs Water Demand"
    ),
    (
        "rainfall_mm",
        "water_available_litres",
        "rainfall_vs_water_availability.png",
        "Rainfall vs Water Availability"
    ),
    (
        "temperature_c",
        "water_demand_litres",
        "temperature_vs_water_demand.png",
        "Temperature vs Water Demand"
    ),
    (
        "daily_supply_hours",
        "supply_demand_gap",
        "supply_hours_vs_shortage_gap.png",
        "Supply Hours vs Supply-Demand Gap"
    ),
    (
        "water_demand_litres",
        "water_available_litres",
        "water_demand_vs_availability_correlation.png",
        "Water Demand vs Water Availability"
    ),
    (
        "humidity",
        "water_available_litres",
        "humidity_vs_water_availability.png",
        "Humidity vs Water Availability"
    )
]

print("\n3. GENERATING RELATIONSHIP PLOTS")

for x, y, filename, title in relationships:
    save_relationship_plot(x, y, filename, title)


# 8. Display individual correlation values
print("\n4. IMPORTANT CORRELATION VALUES")

for x, y, filename, title in relationships:

    value = correlation_matrix.loc[x, y]

    print(f"{x} vs {y}: {value:.4f}")


# 9. Final validation
import os

required_files = [
    "reports/correlation_matrix.csv",
    "reports/eda_plots/correlation_heatmap.png"
]

for x, y, filename, title in relationships:
    required_files.append(
        f"reports/eda_plots/{filename}"
    )

missing_files = [
    file for file in required_files
    if not os.path.exists(file)
]

print("\n5. FILE VALIDATION")

if missing_files:
    print("MISSING FILES:")
    for file in missing_files:
        print(file)
else:
    print("All 8 Step 10 output files exist!")
    print("\nSTEP 10 COMPLETED SUCCESSFULLY!")


# ============================================================
# STEP 11: ADVANCED VISUALIZATIONS
# ============================================================

print("\n" + "=" * 60)
print("STEP 11: ADVANCED VISUALIZATIONS")
print("=" * 60)

import os
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

# Ensure output directory exists
os.makedirs("reports/eda_plots", exist_ok=True)

# Set visual style
sns.set_theme(style="whitegrid")

# ------------------------------------------------------------
# PART A: ADVANCED SEABORN VISUALIZATIONS
# ------------------------------------------------------------

print("\n1. CREATING SEABORN VISUALIZATIONS")

# Chart 1: Water demand distribution by season
plt.figure(figsize=(11, 6))

sns.boxplot(
    data=df,
    x="season",
    y="water_demand_litres"
)

plt.title("Water Demand Distribution Across Seasons")
plt.xlabel("Season")
plt.ylabel("Water Demand (Litres)")
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/seasonal_demand_boxplot.png",
    dpi=300
)
plt.close()

print("Saved: seasonal_demand_boxplot.png")


# Chart 2: Shortage gap by shortage status
plt.figure(figsize=(10, 6))

sns.violinplot(
    data=df,
    x="shortage_status",
    y="supply_demand_gap",
    inner="quartile"
)

plt.title("Supply-Demand Gap by Shortage Status")
plt.xlabel("Shortage Status")
plt.ylabel("Supply-Demand Gap (Litres)")
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/shortage_gap_violinplot.png",
    dpi=300
)
plt.close()

print("Saved: shortage_gap_violinplot.png")


# Chart 3: Water demand vs availability by season
plt.figure(figsize=(10, 7))

sns.scatterplot(
    data=df.sample(
        n=min(5000, len(df)),
        random_state=42
    ),
    x="water_demand_litres",
    y="water_available_litres",
    hue="season",
    alpha=0.65
)

plt.title("Water Demand vs Availability by Season")
plt.xlabel("Water Demand (Litres)")
plt.ylabel("Water Available (Litres)")
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/demand_availability_season_scatter.png",
    dpi=300
)
plt.close()

print("Saved: demand_availability_season_scatter.png")


# Chart 4: Supply hours distribution by season
plt.figure(figsize=(11, 6))

sns.boxplot(
    data=df,
    x="season",
    y="daily_supply_hours"
)

plt.title("Daily Supply Hours Across Seasons")
plt.xlabel("Season")
plt.ylabel("Daily Supply Hours")
plt.tight_layout()

plt.savefig(
    "reports/eda_plots/supply_hours_season_boxplot.png",
    dpi=300
)
plt.close()

print("Saved: supply_hours_season_boxplot.png")


# ------------------------------------------------------------
# PART B: INTERACTIVE PLOTLY VISUALIZATIONS
# ------------------------------------------------------------

print("\n2. CREATING INTERACTIVE PLOTLY VISUALIZATIONS")

# Chart 5: Top 10 wards by average water demand
ward_demand = (
    df.groupby("ward", as_index=False)
    ["water_demand_litres"]
    .mean()
    .sort_values(
        "water_demand_litres",
        ascending=False
    )
    .head(10)
)

fig1 = px.bar(
    ward_demand,
    x="ward",
    y="water_demand_litres",
    title="Top 10 Wards by Average Water Demand",
    labels={
        "ward": "Ward",
        "water_demand_litres": "Average Demand (Litres)"
    },
    color="water_demand_litres"
)

fig1.write_html(
    "reports/eda_plots/interactive_top_10_ward_demand.html"
)

print("Saved: interactive_top_10_ward_demand.html")


# Chart 6: Interactive demand vs availability
fig2 = px.scatter(
    df.sample(
        n=min(5000, len(df)),
        random_state=42
    ),
    x="water_demand_litres",
    y="water_available_litres",
    color="shortage_status",
    hover_data=["ward", "season"],
    title="Interactive Water Demand vs Availability",
    labels={
        "water_demand_litres": "Demand (Litres)",
        "water_available_litres": "Availability (Litres)"
    }
)

fig2.write_html(
    "reports/eda_plots/interactive_demand_vs_availability.html"
)

print("Saved: interactive_demand_vs_availability.html")


# Chart 7: Monthly demand and availability
monthly_plot = (
    df.groupby("month", as_index=False)
    .agg(
        average_demand=("water_demand_litres", "mean"),
        average_available=("water_available_litres", "mean")
    )
)

monthly_plot["month_name"] = pd.to_datetime(
    monthly_plot["month"],
    format="%m"
).dt.month_name()

fig3 = px.line(
    monthly_plot,
    x="month_name",
    y=["average_demand", "average_available"],
    markers=True,
    title="Monthly Average Water Demand vs Availability",
    labels={
        "month_name": "Month",
        "value": "Average Water (Litres)",
        "variable": "Water Metric"
    }
)

fig3.write_html(
    "reports/eda_plots/interactive_monthly_water_analysis.html"
)

print("Saved: interactive_monthly_water_analysis.html")


# Chart 8: Shortage distribution
shortage_plot = (
    df["shortage_status"]
    .value_counts()
    .reset_index()
)

shortage_plot.columns = ["shortage_status", "records"]

fig4 = px.pie(
    shortage_plot,
    names="shortage_status",
    values="records",
    title="Interactive Water Shortage Distribution",
    hole=0.4
)

fig4.write_html(
    "reports/eda_plots/interactive_shortage_distribution.html"
)

print("Saved: interactive_shortage_distribution.html")


# ------------------------------------------------------------
# PART C: FINAL VALIDATION
# ------------------------------------------------------------

print("\n3. VALIDATING STEP 11 OUTPUT FILES")

required_step11_files = [
    "reports/eda_plots/seasonal_demand_boxplot.png",
    "reports/eda_plots/shortage_gap_violinplot.png",
    "reports/eda_plots/demand_availability_season_scatter.png",
    "reports/eda_plots/supply_hours_season_boxplot.png",
    "reports/eda_plots/interactive_top_10_ward_demand.html",
    "reports/eda_plots/interactive_demand_vs_availability.html",
    "reports/eda_plots/interactive_monthly_water_analysis.html",
    "reports/eda_plots/interactive_shortage_distribution.html"
]

missing_step11_files = [
    file for file in required_step11_files
    if not os.path.exists(file)
]

if missing_step11_files:
    print("\nMISSING FILES:")
    for file in missing_step11_files:
        print(file)

    raise FileNotFoundError(
        "Some Step 11 visualization files were not generated."
    )

print("All 8 advanced visualization files exist!")

print("\nSTEP 11 COMPLETED SUCCESSFULLY!")


# ============================================================
# STEP 12: FINAL EDA REPORT GENERATION
# ============================================================

print("\n" + "=" * 60)
print("STEP 12: FINAL EDA REPORT GENERATION")
print("=" * 60)

from pathlib import Path

# Create report directory
report_dir = Path("reports")
plot_dir = report_dir / "eda_plots"

report_dir.mkdir(parents=True, exist_ok=True)

# Ensure date column is datetime
df["date"] = pd.to_datetime(df["date"])

# ------------------------------------------------------------
# 1. DATASET SUMMARY
# ------------------------------------------------------------

total_records = len(df)
total_columns = len(df.columns)
total_wards = df["ward"].nunique()

missing_values = int(df.isnull().sum().sum())
duplicate_records = int(df.duplicated().sum())

date_start = df["date"].min().strftime("%Y-%m-%d")
date_end = df["date"].max().strftime("%Y-%m-%d")

shortage_count = int((df["shortage_status"] == "Shortage").sum())
sufficient_count = int((df["shortage_status"] == "Sufficient").sum())

shortage_percentage = shortage_count / total_records * 100
sufficient_percentage = sufficient_count / total_records * 100

# ------------------------------------------------------------
# 2. GENERAL STATISTICS
# ------------------------------------------------------------

average_demand = df["water_demand_litres"].mean()
average_available = df["water_available_litres"].mean()
average_gap = df["supply_demand_gap"].mean()
average_supply_hours = df["daily_supply_hours"].mean()

average_ratio = df["supply_demand_ratio"].mean()
average_population = df["population"].mean()

# ------------------------------------------------------------
# 3. WARD-WISE ANALYSIS
# ------------------------------------------------------------

ward_analysis = (
    df.groupby("ward")
    .agg(
        average_demand=("water_demand_litres", "mean"),
        average_available=("water_available_litres", "mean"),
        average_gap=("supply_demand_gap", "mean"),
        shortage_records=("shortage_status",
                          lambda x: (x == "Shortage").sum()),
        total_records=("shortage_status", "count")
    )
    .reset_index()
)

ward_analysis["shortage_percentage"] = (
    ward_analysis["shortage_records"]
    / ward_analysis["total_records"] * 100
)

top_demand_ward = ward_analysis.loc[
    ward_analysis["average_demand"].idxmax()
]

highest_shortage_ward = ward_analysis.loc[
    ward_analysis["shortage_percentage"].idxmax()
]

largest_gap_ward = ward_analysis.loc[
    ward_analysis["average_gap"].idxmax()
]

# ------------------------------------------------------------
# 4. MONTHLY ANALYSIS
# ------------------------------------------------------------

monthly_analysis = (
    df.groupby("month")
    .agg(
        average_demand=("water_demand_litres", "mean"),
        average_available=("water_available_litres", "mean"),
        average_gap=("supply_demand_gap", "mean")
    )
    .reset_index()
)

monthly_analysis["month_name"] = pd.to_datetime(
    monthly_analysis["month"].astype(str),
    format="%m"
).dt.month_name()

highest_demand_month = monthly_analysis.loc[
    monthly_analysis["average_demand"].idxmax()
]

lowest_demand_month = monthly_analysis.loc[
    monthly_analysis["average_demand"].idxmin()
]

# ------------------------------------------------------------
# 5. SEASONAL ANALYSIS
# ------------------------------------------------------------

seasonal_analysis = (
    df.groupby("season")
    .agg(
        average_demand=("water_demand_litres", "mean"),
        average_available=("water_available_litres", "mean"),
        average_gap=("supply_demand_gap", "mean"),
        shortage_records=("shortage_status",
                          lambda x: (x == "Shortage").sum()),
        total_records=("shortage_status", "count")
    )
    .reset_index()
)

seasonal_analysis["shortage_percentage"] = (
    seasonal_analysis["shortage_records"]
    / seasonal_analysis["total_records"] * 100
)

# ------------------------------------------------------------
# 6. CORRELATION ANALYSIS
# ------------------------------------------------------------

correlation_matrix = df.corr(numeric_only=True)

important_correlations = {
    "Population vs Water Demand":
        correlation_matrix.loc[
            "population", "water_demand_litres"
        ],

    "Supply Hours vs Supply-Demand Gap":
        correlation_matrix.loc[
            "daily_supply_hours", "supply_demand_gap"
        ],

    "Water Demand vs Water Availability":
        correlation_matrix.loc[
            "water_demand_litres", "water_available_litres"
        ],

    "Rainfall vs Water Availability":
        correlation_matrix.loc[
            "rainfall_mm", "water_available_litres"
        ],

    "Temperature vs Water Demand":
        correlation_matrix.loc[
            "temperature_c", "water_demand_litres"
        ]
}

# ------------------------------------------------------------
# 7. SAVE KEY FINDINGS CSV
# ------------------------------------------------------------

findings = [
    ["Total Records", total_records],
    ["Total Columns", total_columns],
    ["Unique Wards", total_wards],
    ["Missing Values", missing_values],
    ["Duplicate Records", duplicate_records],
    ["Average Population", round(average_population, 2)],
    ["Average Water Demand (Litres)", round(average_demand, 2)],
    ["Average Water Availability (Litres)", round(average_available, 2)],
    ["Average Supply-Demand Gap (Litres)", round(average_gap, 2)],
    ["Average Supply Hours", round(average_supply_hours, 2)],
    ["Average Supply-Demand Ratio", round(average_ratio, 3)],
    ["Shortage Records", shortage_count],
    ["Shortage Percentage", round(shortage_percentage, 2)],
    ["Sufficient Records", sufficient_count],
    ["Sufficient Percentage", round(sufficient_percentage, 2)],
    ["Highest Demand Ward", top_demand_ward["ward"]],
    ["Highest Shortage Percentage Ward",
     highest_shortage_ward["ward"]],
    ["Largest Average Gap Ward", largest_gap_ward["ward"]],
    ["Highest Demand Month", highest_demand_month["month_name"]],
    ["Lowest Demand Month", lowest_demand_month["month_name"]]
]

findings_df = pd.DataFrame(
    findings,
    columns=["Finding", "Value"]
)

findings_df.to_csv(
    report_dir / "eda_key_findings.csv",
    index=False
)

# ------------------------------------------------------------
# 8. MARKDOWN TABLE HELPER
# ------------------------------------------------------------

def create_markdown_table(dataframe):
    if dataframe.empty:
        return "No data available."

    headers = [str(column) for column in dataframe.columns]

    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |"
    ]

    for _, row in dataframe.iterrows():
        values = []

        for value in row:
            if isinstance(value, (float, int)):
                values.append(f"{value:,.2f}")
            else:
                values.append(str(value))

        lines.append("| " + " | ".join(values) + " |")

    return "\n".join(lines)


# ------------------------------------------------------------
# 9. PREPARE REPORT TABLES
# ------------------------------------------------------------

top_wards_table = ward_analysis.nlargest(
    10, "average_demand"
)[["ward", "average_demand", "average_available",
   "average_gap", "shortage_percentage"]].copy()

top_wards_table = top_wards_table.round(2)

monthly_table = monthly_analysis[
    ["month_name", "average_demand",
     "average_available", "average_gap"]
].copy().round(2)

seasonal_table = seasonal_analysis[
    ["season", "average_demand", "average_available",
     "average_gap", "shortage_percentage"]
].copy().round(2)

correlation_table = pd.DataFrame(
    list(important_correlations.items()),
    columns=["Relationship", "Correlation"]
).round(4)

# ------------------------------------------------------------
# 10. VISUALIZATION INVENTORY
# ------------------------------------------------------------

visualization_files = sorted(
    list(plot_dir.glob("*.png"))
    + list(plot_dir.glob("*.html"))
)

visualization_list = "\n".join(
    f"- `{file.relative_to(report_dir).as_posix()}`"
    for file in visualization_files
)

# ------------------------------------------------------------
# 11. GENERATE FINAL REPORT
# ------------------------------------------------------------

report_content = f"""# AquaPulse AI
## Final Exploratory Data Analysis Report

**Project:** AquaPulse AI - Water Demand and Shortage Intelligence

**Study Area:** Bhubaneswar, Odisha, India

**Analysis Period:** {date_start} to {date_end}

**Dataset Type:** Synthetic Dataset

---

# 1. Executive Summary

AquaPulse AI is a data science project designed to study
ward-level water demand, water availability and potential
water shortages.

This report presents exploratory analysis of
{total_records:,} synthetic records across {total_wards}
wards.

The analysis examines population, water demand,
water availability, supply hours, weather variables,
seasonal patterns and shortage distribution.

**Important:** All results in this report are based on
synthetic data. They must not be interpreted as actual
municipal water measurements.

# 2. Dataset Overview

| Metric | Value |
|---|---:|
| Total Records | {total_records:,} |
| Total Columns | {total_columns} |
| Unique Wards | {total_wards} |
| Missing Values | {missing_values} |
| Duplicate Records | {duplicate_records} |
| Starting Date | {date_start} |
| Ending Date | {date_end} |
| Dataset Type | Synthetic |

# 3. Data Quality Assessment

- Missing values: {missing_values}
- Duplicate records: {duplicate_records}
- Unique wards: {total_wards}
- Total observations: {total_records:,}

The cleaned dataset passed the missing-value and
duplicate-record checks performed during preprocessing.

# 4. Descriptive Statistical Findings

| Metric | Average |
|---|---:|
| Population | {average_population:,.2f} |
| Water Demand (Litres) | {average_demand:,.2f} |
| Water Availability (Litres) | {average_available:,.2f} |
| Supply-Demand Gap (Litres) | {average_gap:,.2f} |
| Daily Supply Hours | {average_supply_hours:.2f} |
| Supply-Demand Ratio | {average_ratio:.3f} |

# 5. Water Shortage Analysis

| Category | Records | Percentage |
|---|---:|---:|
| Shortage | {shortage_count:,} | {shortage_percentage:.2f}% |
| Sufficient | {sufficient_count:,} | {sufficient_percentage:.2f}% |

The synthetic dataset contains a higher proportion of
records classified as shortage.

This distribution reflects the dataset-generation
process and is not an estimate of real-world shortage
frequency in Bhubaneswar.

# 6. Ward-wise Water Analysis

Top 10 wards ranked by average water demand:

{create_markdown_table(top_wards_table)}

**Highest average demand:** {top_demand_ward['ward']}

**Highest shortage-record percentage:** {highest_shortage_ward['ward']}

**Largest average supply-demand gap:** {largest_gap_ward['ward']}

These rankings are descriptive results from the
synthetic dataset.

# 7. Monthly Water Analysis

{create_markdown_table(monthly_table)}

- Highest average demand month: {highest_demand_month['month_name']}
- Lowest average demand month: {lowest_demand_month['month_name']}

# 8. Seasonal Water Analysis

{create_markdown_table(seasonal_table)}

The seasonal analysis uses the following Indian
season classification:

- Winter: December, January and February
- Summer: March, April and May
- Monsoon: June, July, August and September
- Post-Monsoon: October and November

# 9. Correlation Analysis

{create_markdown_table(correlation_table)}

Correlation indicates statistical association,
not necessarily causation.

Some strong relationships are expected because
population and supply hours are used in the synthetic
data-generation formulas.

Near-zero weather correlations do not establish
that weather has no effect on real-world water supply.

# 10. Generated Visualizations

A total of {len(visualization_files)} visualization
files were found in the EDA plots directory.

{visualization_list}

Interactive HTML charts can be opened in a web browser.

# 11. Key Findings

1. The dataset contains {total_records:,} observations
   across {total_wards} wards.

2. Average water demand is
   {average_demand:,.2f} litres.

3. Average water availability is
   {average_available:,.2f} litres.

4. The average supply-demand gap is
   {average_gap:,.2f} litres.

5. {shortage_percentage:.2f}% of synthetic records are
   classified as shortage.

6. {top_demand_ward['ward']} has the highest average
   demand in the dataset.

7. {largest_gap_ward['ward']} has the largest average
   supply-demand gap.

# 12. Dataset Limitations

The following limitations must be considered:

- The dataset is synthetic, not official municipal data.
- Dates are randomly sampled, not continuous daily
  observations for every ward.
- Weather variables are synthetically generated.
- Monthly and seasonal findings are descriptive only.
- The shortage labels are derived from the
  supply-demand gap.
- Strong correlations may be caused by the
  synthetic generation formulas.
- These findings cannot establish actual water
  shortages or predict real municipal conditions.

# 13. Future Scope

Possible future improvements include:

- Collecting verified municipal water-supply data.
- Integrating real geographic ward boundaries.
- Obtaining reliable weather observations.
- Developing and validating shortage prediction models.
- Building a ward-level interactive dashboard.
- Creating explainable recommendations for
  water distribution planning.
- Testing the system with independent real-world data.

# 14. Conclusion

The exploratory data analysis stage of AquaPulse AI
has examined dataset quality, statistical
distributions, water demand, availability, ward-level
patterns, shortage distribution, monthly and seasonal
patterns, correlations and advanced visualizations.

The results provide a foundation for the next stages
of the project, including feature engineering,
machine learning and decision-support development.

However, real-world conclusions will require
verified municipal data and independent validation.

---

**Project:** AquaPulse AI

**Report:** Final EDA Report

**Dataset:** Synthetic

**Status:** Exploratory Data Analysis Report Generated
"""

report_path = report_dir / "AquaPulse_AI_Final_EDA_Report.md"

with open(report_path, "w", encoding="utf-8") as file:
    file.write(report_content)

# ------------------------------------------------------------
# 12. FINAL VALIDATION
# ------------------------------------------------------------

print("\n1. REPORT GENERATION")
print("Final EDA report saved:", report_path)

print("\n2. KEY FINDINGS CSV")
print("Key findings saved:", report_dir / "eda_key_findings.csv")

print("\n3. REPORT VALIDATION")

required_files = [
    report_dir / "AquaPulse_AI_Final_EDA_Report.md",
    report_dir / "eda_key_findings.csv"
]

for file in required_files:
    if file.exists() and file.stat().st_size > 0:
        print("VERIFIED:", file)
    else:
        raise FileNotFoundError(
            f"Report file missing or empty: {file}"
        )

print("\nTotal visualizations included in inventory:",
      len(visualization_files))

print("\n" + "=" * 60)
print("STEP 12 COMPLETED SUCCESSFULLY!")
print("LEVEL 4: EXPLORATORY DATA ANALYSIS COMPLETED!")
print("=" * 60)
