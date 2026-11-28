# Explainable Electricity Price Forecasting | Hungary

An MSc thesis project investigating **hourly day-ahead electricity prices in Hungary**, with a focus on forecasting and explainable artificial intelligence (XAI).

**Current public repository scope:** data understanding and exploratory data analysis (EDA). Forecasting models and XAI results are not included in this initial release.

## Research context

- **Market:** Hungary (HU)
- **Target:** `PRICE_HU`, hourly day-ahead electricity price (EUR/MWh)
- **Dataset period:** 2020-01-01 to 2026-11-09
- **Original dataset:** 60,120 rows and 598 columns
- **Hungary-focused subset:** 60,120 rows and 63 columns

The source dataset includes market prices, generation and consumption fundamentals, cross-border indicators, commodity prices, and external forecast series. The Hungary-focused subset is a *candidate feature inventory*, not a finalized modeling feature set.

## Work completed in this release

### 01 — Data audit

`notebooks/01_data_audit.ipynb`

- Inspect the source dataset's shape, column types, distributions, and missingness using `skimpy`.
- Establish an initial understanding of the multi-market data.

### 02 — Hungary data preparation and EDA

`notebooks/02_hu_data_preparation.ipynb`

- Select 63 relevant columns for the Hungarian market.
- Preserve the original rows and save a Hungary-scoped dataset in Parquet format locally.
- Inspect timestamps and daylight-saving-time transitions.
- Summarize missing values overall and by year.
- Record first and last observed values for features with missing data.
- Analyze `PRICE_HU` by year, month, and delivery hour, including negative prices and high-price observations.

### Selected observations

- `PRICE_HU` has no missing values in the supplied period.
- The timestamp series contains seven repeated local-hour labels in October and seven two-hour jumps in March, consistent with daylight-saving-time transitions. The precise source timezone still needs confirmation.
- Some missingness reflects limited historical coverage rather than isolated gaps. For example, BEX series begin in late 2022, while the supplied gas/EUA series begin in January 2024.
- The target distribution changes substantially between years; negative-price hours become more frequent in the later part of the sample.

These are **descriptive observations**, not causal findings or validated forecasting conclusions.

## Repository structure

```text
.
├── README.md
├── requirements.txt
├── .gitignore
├── notebooks/
│   ├── 01_data_audit.ipynb
│   └── 02_hu_data_preparation.ipynb
├── data/
│   └── README.md
├── reports/
│   └── tables/
│       ├── hu_feature_availability_v01.csv
│       ├── hu_missing_by_year_v01.csv
│       └── hu_target_summary_by_year_v01.csv
└── figures/
    ├── hu_monthly_mean_median_v01.png
    └── hu_hourly_price_patterns_by_year_v01.png
```

Tables and figures are included **only if their publication is authorized**. The structure above is the intended repository layout; individual outputs may be omitted until reviewed.

## Data access and reproducibility

The underlying Excel dataset and derived row-level Parquet files are **not distributed** in this repository. Access to the source data must be obtained separately from its owner, subject to applicable permissions.

To reproduce the analysis in Google Colab:

1. Obtain authorized access to the source dataset.
2. Place it in your own Google Drive and update the input paths in the notebooks.
3. Install the packages listed in `requirements.txt`.
4. Run notebook 01, then notebook 02. Notebook 02 creates the scoped Parquet file and EDA outputs.

The notebooks were originally developed in Google Colab and contain Drive-specific paths. They are **not plug-and-play without the source data and path configuration**.

## Methodological considerations

- Daylight-saving-time duplicates are not automatically removed or averaged.
- Missing values are not filled indiscriminately, especially when entire historical periods are absent.
- First/last non-missing observations describe **coverage**, not when a feature was published or available for a real forecast.
- The availability of market fundamentals at forecast issuance time must be verified before they are used in an operational day-ahead forecasting experiment.

## Next steps

Future work will investigate leakage-aware feature construction, chronological validation, machine-learning and deep-learning forecasting, comparison with suitable benchmarks, and global/local SHAP-based explanations, including negative prices and price spikes.

## Status

**In progress — initial data audit and Hungary EDA.** This repository does not yet present final thesis findings.
