# AquaPulse AI
## Final Exploratory Data Analysis Report

**Project:** AquaPulse AI - Water Demand and Shortage Intelligence

**Study Area:** Bhubaneswar, Odisha, India

**Analysis Period:** 2024-01-01 to 2026-12-31

**Dataset Type:** Synthetic Dataset 

---

# 1. Executive Summary

AquaPulse AI is a data science project designed to study
ward-level water demand, water availability and potential
water shortages.

This report presents exploratory analysis of
20,000 synthetic records across 40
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
| Total Records | 20,000 |
| Total Columns | 19 |
| Unique Wards | 40 |
| Missing Values | 0 |
| Duplicate Records | 0 |
| Starting Date | 2024-01-01 |
| Ending Date | 2026-12-31 |
| Dataset Type | Synthetic |

# 3. Data Quality Assessment

- Missing values: 0
- Duplicate records: 0
- Unique wards: 40
- Total observations: 20,000

The cleaned dataset passed the missing-value and
duplicate-record checks performed during preprocessing.

# 4. Descriptive Statistical Findings

| Metric | Average |
|---|---:|
| Population | 17,361.47 |
| Water Demand (Litres) | 2,343,598.90 |
| Water Availability (Litres) | 1,759,574.65 |
| Supply-Demand Gap (Litres) | 584,024.25 |
| Daily Supply Hours | 7.50 |
| Supply-Demand Ratio | 0.752 |

# 5. Water Shortage Analysis

| Category | Records | Percentage |
|---|---:|---:|
| Shortage | 15,073 | 75.37% |
| Sufficient | 4,927 | 24.64% |

The synthetic dataset contains a higher proportion of
records classified as shortage.

This distribution reflects the dataset-generation
process and is not an estimate of real-world shortage
frequency in Bhubaneswar.

# 6. Ward-wise Water Analysis

Top 10 wards ranked by average water demand:

| ward | average_demand | average_available | average_gap | shortage_percentage |
| --- | --- | --- | --- | --- |
| Ward_36 | 3,316,427.40 | 2,570,007.52 | 746,419.88 | 71.60 |
| Ward_13 | 3,311,150.85 | 2,522,891.93 | 788,258.92 | 73.20 |
| Ward_12 | 3,244,216.32 | 2,412,221.11 | 831,995.22 | 77.00 |
| Ward_33 | 3,233,161.43 | 2,333,047.18 | 900,114.25 | 79.20 |
| Ward_05 | 3,127,700.96 | 2,420,561.57 | 707,139.39 | 71.40 |
| Ward_29 | 3,098,330.27 | 2,349,934.25 | 748,396.03 | 72.80 |
| Ward_39 | 3,088,708.71 | 2,395,529.39 | 693,179.32 | 73.60 |
| Ward_31 | 3,043,496.27 | 2,252,973.29 | 790,522.99 | 77.80 |
| Ward_21 | 3,008,658.40 | 2,238,011.69 | 770,646.71 | 75.40 |
| Ward_30 | 2,994,033.27 | 2,226,640.79 | 767,392.48 | 73.40 |

**Highest average demand:** Ward_36

**Highest shortage-record percentage:** Ward_16

**Largest average supply-demand gap:** Ward_33

These rankings are descriptive results from the
synthetic dataset.

# 7. Monthly Water Analysis

| month_name | average_demand | average_available | average_gap |
| --- | --- | --- | --- |
| January | 2,373,091.96 | 1,778,286.89 | 594,805.06 |
| February | 2,340,355.09 | 1,756,089.96 | 584,265.13 |
| March | 2,336,100.95 | 1,747,279.84 | 588,821.11 |
| April | 2,321,658.27 | 1,745,312.19 | 576,346.08 |
| May | 2,336,222.47 | 1,745,022.00 | 591,200.47 |
| June | 2,357,324.62 | 1,776,521.21 | 580,803.41 |
| July | 2,359,524.27 | 1,761,980.26 | 597,544.02 |
| August | 2,318,484.32 | 1,742,795.93 | 575,688.39 |
| September | 2,322,564.43 | 1,760,632.03 | 561,932.41 |
| October | 2,363,767.61 | 1,793,787.31 | 569,980.30 |
| November | 2,345,760.17 | 1,742,328.26 | 603,431.91 |
| December | 2,348,514.29 | 1,764,347.64 | 584,166.65 |

- Highest average demand month: January
- Lowest average demand month: August

# 8. Seasonal Water Analysis

| season | average_demand | average_available | average_gap | shortage_percentage |
| --- | --- | --- | --- | --- |
| Monsoon | 2,339,198.79 | 1,760,266.97 | 578,931.82 | 74.93 |
| Post-Monsoon | 2,355,016.53 | 1,768,779.75 | 586,236.78 | 75.88 |
| Summer | 2,331,455.64 | 1,745,894.69 | 585,560.94 | 75.70 |
| Winter | 2,354,154.97 | 1,766,362.10 | 587,792.87 | 75.26 |

The seasonal analysis uses the following Indian
season classification:

- Winter: December, January and February
- Summer: March, April and May
- Monsoon: June, July, August and September
- Post-Monsoon: October and November

# 9. Correlation Analysis

| Relationship | Correlation |
| --- | --- |
| Population vs Water Demand | 0.98 |
| Supply Hours vs Supply-Demand Gap | -0.91 |
| Water Demand vs Water Availability | 0.55 |
| Rainfall vs Water Availability | -0.00 |
| Temperature vs Water Demand | 0.01 |

Correlation indicates statistical association,
not necessarily causation.

Some strong relationships are expected because
population and supply hours are used in the synthetic
data-generation formulas.

Near-zero weather correlations do not establish
that weather has no effect on real-world water supply.

# 10. Generated Visualizations

A total of 42 visualization
files were found in the EDA plots directory.

- `eda_plots/all_40_ward_demand.png`
- `eda_plots/correlation_heatmap.png`
- `eda_plots/daily_supply_hours_distribution.png`
- `eda_plots/demand_availability_season_scatter.png`
- `eda_plots/humidity_distribution.png`
- `eda_plots/humidity_vs_water_availability.png`
- `eda_plots/interactive_demand_vs_availability.html`
- `eda_plots/interactive_monthly_water_analysis.html`
- `eda_plots/interactive_shortage_distribution.html`
- `eda_plots/interactive_top_10_ward_demand.html`
- `eda_plots/monthly_shortage_percentage.png`
- `eda_plots/monthly_water_availability.png`
- `eda_plots/monthly_water_demand.png`
- `eda_plots/population_distribution.png`
- `eda_plots/population_vs_demand.png`
- `eda_plots/population_vs_water_demand_correlation.png`
- `eda_plots/rainfall_mm_distribution.png`
- `eda_plots/rainfall_vs_water_availability.png`
- `eda_plots/seasonal_demand_boxplot.png`
- `eda_plots/seasonal_demand_vs_availability.png`
- `eda_plots/seasonal_rainfall.png`
- `eda_plots/seasonal_shortage_percentage.png`
- `eda_plots/seasonal_water_demand.png`
- `eda_plots/shortage_gap_violinplot.png`
- `eda_plots/shortage_status_distribution.png`
- `eda_plots/shortage_vs_sufficient.png`
- `eda_plots/supply_hours_season_boxplot.png`
- `eda_plots/supply_hours_vs_shortage_gap.png`
- `eda_plots/temperature_c_distribution.png`
- `eda_plots/temperature_vs_water_demand.png`
- `eda_plots/top_10_ward_availability.png`
- `eda_plots/top_10_ward_demand.png`
- `eda_plots/ward_average_shortage_gap.png`
- `eda_plots/ward_demand_vs_availability.png`
- `eda_plots/ward_population_vs_demand.png`
- `eda_plots/ward_shortage_percentage.png`
- `eda_plots/ward_supply_demand_gap.png`
- `eda_plots/water_available_litres_distribution.png`
- `eda_plots/water_demand_analysis.png`
- `eda_plots/water_demand_litres_distribution.png`
- `eda_plots/water_demand_vs_availability_correlation.png`
- `eda_plots/yearly_water_demand.png`

Interactive HTML charts can be opened in a web browser.

# 11. Key Findings

1. The dataset contains 20,000 observations
   across 40 wards.

2. Average water demand is
   2,343,598.90 litres.

3. Average water availability is
   1,759,574.65 litres.

4. The average supply-demand gap is
   584,024.25 litres.

5. 75.37% of synthetic records are
   classified as shortage.

6. Ward_36 has the highest average
   demand in the dataset.

7. Ward_33 has the largest average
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
