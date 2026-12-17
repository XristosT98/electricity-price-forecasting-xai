# Decision Log - Thesis_Electricity_XAI

Record of methodological and project decisions, with the reason for each.
Newest entries at the bottom. Status: **decided**, **proposed** (awaiting supervisor), **open**.

---

## 2026-12-17

### D01 - Project environment (decided)
- Local Windows laptop, Python 3.14, virtual environment `.venv`, packages in `requirements.txt`.
- All paths come from `02_codes/project_paths.py`; no hardcoded paths.
- Code, comments and notebook text in English.
- **Reason:** reproducibility and portability; Colab is no longer used for CPU work.

### D02 - Version control and publication (decided)
- Public GitHub repository. `01_data/`, `03_outputs/`, `04_models/` and all PDFs are excluded via `.gitignore`.
- `nbstripout` removes notebook outputs before every commit.
- **Reason:** the data and the PPC forecast results may not be published without permission from the data owner.

### D03 - Reproducibility of the Colab results (decided)
- All notebooks re-run locally (pandas 3.1.2, scikit-learn 1.10.0).
- Data, EDA tables, naive baselines, Ridge and PPC metrics: identical to Colab.
- HistGradientBoosting: differences up to ~0.3 EUR/MWh MAE (numerical / library-version effects). Conclusions unchanged.
- **Consequence:** differences below ~0.5 EUR/MWh are treated as noise; model superiority is claimed only with a Diebold-Mariano test.

### D04 - Notebook 06 removed (decided)
- `fg-data-profiling` is incompatible with pandas 3; the Colab HTML report is kept locally as reference only.

### D05 - Forecast issuance time and price lags (decided, from supervisor instructions)
- Supervisor: `PRICE_RS`, `PRICE_EXAA_AT`, `PRICE_EXAA_DE` may be used without lag (published before the HU price); all other prices only with lags.
- Implied issuance time: after the EXAA results (~10:15 D-1) and before the SDAC gate closure (12:00 D-1).
- **Consequence:** HU prices of day D-1 are known at issuance, so lag D-1 is allowed. The Colab experiments (shortest lag D-2) were more conservative than necessary and will be redone under the new protocol.

### D06 - Missing values (decided)
- Only forward fill (past information) where justified; **no backward fill** (uses future values = leakage).

### D07 - Model families (decided)
1. Benchmarks: naive (weekday-dependent, as in Biro et al.) and LEAR (Lago et al. 2021).
2. Tree-based ensemble: LightGBM or CatBoost (to be chosen).
3. Neural network: DNN/MLP.
4. Transformer: Temporal Fusion Transformer (TFT), trained on Google Colab with GPU.
- **Reason:** the thesis brief explicitly names tree-based ensembles, ANNs and transformers; LEAR/naive are standard EPF benchmarks; TFT uses known future covariates (EXAA prices, calendar) and has built-in interpretability that can be compared with SHAP.
- No new model is trained before the forecasting protocol is written.

### Open questions for the supervisor
1. Are `CON_HU`, `WIND_HU`, `SPV_HU`, `NUC_HU`, `HYDRO_HU`, `RDL_HU` actual values or day-ahead forecasts?
2. What are PPC1 / PPC2, when is each update issued?
3. Is there a known issue with PPC2 in July-August 2024 (forecasts above 2,000 EUR/MWh)?
4. May PPC results be reported in the thesis?
5. Deadline, language and expected length of the thesis.
