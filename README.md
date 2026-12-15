# COVID-19 Clinical Phenotyping · Oaxaca, Mexico (2020–2022)

> **Version v1.1.0** contains the notebooks that reproduce the manuscript. Release v.1.0.0 ([10.5281/zenodo.25220525](https://doi.org/10.5281/zenodo.25220525)) contains only preliminary notebooks.


Reproducible code for the manuscript:

> Jiménez-Alcantar, D., Chapa-Vergara, S. V., & Mendoza, S. *Responsible unsupervised risk stratification for public-health information systems: a reproducible, patient-level clustering framework applied to COVID-19 in Oaxaca, Mexico.* (under review)

Departamento de Computación, CINVESTAV-IPN · Part of **SIGES** (*Sistema de Información Geoespacial en Salud*).

## What this repository contains

| Notebook | Purpose | Open |
|---|---|---|
| `Extraccion_COVID_Oaxaca.ipynb` | Builds the analytic cohort from the DGE open data: reads the 2020–2022 files in chunks, keeps Oaxaca residents, removes duplicates, recodes variables and writes the cohort flow table. | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/djimenezapp/COVID19-Clinical-Phenotyping/blob/main/Extraccion_COVID_Oaxaca.ipynb) |
| `Experimentos_Clustering_COVID_Oaxaca_v2.ipynb` | All experiments reported in the manuscript (E0–E31). | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/djimenezapp/COVID19-Clinical-Phenotyping/blob/main/Experimentos_Clustering_COVID_Oaxaca_v2.ipynb) |
| `Experimentos_Clustering_COVID_Oaxaca.ipynb` | First version of the experiments (kept for traceability; superseded by v2). | |

### Experiments (v2)

| ID | Experiment | Main outputs |
|---|---|---|
| E0 | Data dictionary, quality audit and cohort flow | T03, T03a, F01, F01b |
| E12 | Dimensionality reduction: retention rules and agreement with the full-space partition | T24–T26b, F11 |
| E1 | Selection of *k* with K-Means in three representations (R1 z-score + PCA, R2 binary + age/100, R3 binary + ordinal age) | T04, T04b, F02 |
| E2 | Fuzzy C-Means validity indices | T05, F03 |
| E3 | Gaussian mixtures and latent class analysis (BIC) | T06, F04 |
| E4 | Comparison of seven algorithms at fixed *k* | T07–T08, F05 |
| E8 | Supervised references (age + year, simple rule, full logistic model) | T18 |
| E11 | Extended sweep of *k* (2–16) and *k* = 9 vs *k* = 10 | T27–T29b, F12–F13 |
| E5 | Final clinical profiles, outcome rates, adjusted odds ratios, fuzzy membership | T09–T11, F06, F09 |
| E9 | Cluster-wise bootstrap Jaccard stability (Hennig, 2007) | T19–T20 |
| E13 | BIC robustness, DeLong confidence intervals, patient-level uncertainty | T30–T32b |
| E6 | Sensitivity by year, seed and pneumonia | T12–T14, F07 |
| E7 | Spatial layer: empirical Bayes, Moran's *I*, LISA with FDR | T15–T18, F08 |
| E14 | Information-leakage audit (nested CV) and temporal validation (fit 2020–2021, test 2022) | T33–T34b |
| E15 | Extended bootstrap (B = 100, full-size resamples), per-profile 95 % intervals, uncertainty bands | T35–T35c |
| E16 | Ablation of inputs and of design choices | T36–T37 |
| E17 | Equity: discrimination and calibration by sex, indigenous identity and language, municipality size, institution and unit type | T38–T38b |
| E18 | Characterization of patients with intermediate fuzzy membership | T39 |
| E19 | External validation in another state (Chihuahua); runs only if the state's cohort exists | T40–T40b |
| E20 | Unified stability comparison of *k* = 8–11 (B = 200; B = 500 for *k* = 9), three-state patient uncertainty with Wilson intervals | T41–T42c |
| E21 | Likelihood criteria for *k*: BIC, ICL and held-out log-likelihood of the latent class model | T43 |
| E22 | Sensitivity to the FCM fuzzifier and to the age cut-points | T44–T45 |
| E23 | Prognostic gain recomputed from one source with bootstrap intervals | T46 |
| E24 | Equity: recalibration model adjusting for unit type, institution, municipality size and sex | T47 |
| E25 | Leave-one-year-out temporal validation | T48 |
| E26 | Reconciliation of internal indices across representations and spaces | T49 |
| E27 | Audit records for individual patients (verified by assertion) and global vs audited report | T50–T51b |
| E28 | Spatial layer under a common risk (200 simulations, 999 permutations) and with a 6-nearest-neighbour matrix | T52, T52b |
| E29 | Value added to age and year, subgroup differences, missing Indigenous data, full model with sex | T53–T56 |
| E30 | Internal geographic validation with six spatial blocks | T57 |
| E31 | Equity table with the final uncertainty protocol | T38c |
| E10 | Empirical computational cost | T21–T23, F10 |

## How to reproduce

1. Download the historical COVID-19 open databases for 2020, 2021 and 2022 from the Mexican Ministry of Health (DGE): <https://www.gob.mx/salud/documentos/datos-abiertos-152127>.
2. Upload the `.zip`/`.rar`/`.csv` files to a Google Drive folder named `Datos COVID`.
3. Run `Extraccion_COVID_Oaxaca.ipynb` (*Runtime → Run all*). It writes the cohort to `Datos COVID/procesados/`.
4. Place the municipal boundaries of Oaxaca (INEGI Marco Geoestadístico, GeoPackage with `CVEGEO` or `CVE_ENT`/`CVE_MUN`) at `Datos COVID/insumos/limites_municipales_oaxaca.gpkg`. This file is only needed for maps and spatial statistics (E7).
5. Run `Experimentos_Clustering_COVID_Oaxaca_v2.ipynb`. All tables, figures (PNG 300 dpi and PDF), per-patient labels, configuration and library versions are written to `Datos COVID/experimentos_clustering_oaxaca_v2/`.

Every random step uses a fixed seed (42). A complete run takes about 38 minutes on a two-core machine. To analyse another state, change `CLAVE_ENTIDAD` and `NOMBRE_ENTIDAD` in the extraction notebook (e.g., `"08"` and `"chihuahua"`). For the external validation (E19), generate `procesados/covid_chihuahua_pacientes_confirmados.parquet` this way and rerun the experiments notebook.

### Running outside Colab

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt jupyter
jupyter nbconvert --to notebook --execute Experimentos_Clustering_COVID_Oaxaca_v2.ipynb
```

Set the environment variable `DATOS_COVID` to the folder that contains `procesados/` and `insumos/` (for example `export DATOS_COVID=/path/to/Datos_COVID`). In Colab the notebook mounts Google Drive and uses `MyDrive/Datos COVID`. The notebook detects the environment by itself, so the same file runs in Colab and in VS Code.

### Expected key results (reference run)

| Quantity | Value |
|---|---|
| Cohort | 152,226 patients, 551 municipalities |
| Distinct input patterns (R3) | 806 |
| AUC death: profiles + year / full model / simple rule | 0.889 / 0.904 / 0.900 |
| Nested-CV AUC death (profiles refitted per fold) | 0.8885 |
| Temporal transfer to 2022: ARI vs refit / AUC | 0.992 / 0.882 |
| Global bootstrap ARI (B = 500) | 0.968 |
| Stable profiles (Jaccard ≥ 0.75), k = 8 / 9 / 10 / 11 | 5 / 7 / 5 / 8 |
| Prognostic gain retained (from year / from age + year) | 92 % / 22 % |
| Equity: O/E deaths, indigenous-language speakers | 1.95 |
| Moran's *I* (smoothed high-risk share) | 0.207 |
| LISA high–high + low–low clusters after FDR | 21 |

Small differences in the last decimal can occur across library versions.

## Main results (v2, Oaxaca 2020–2022, *n* = 152,226)

- Nine profiles combining age strata and comorbidity; case fatality 0.4%–22.4%; unchanged when fitted within training folds or on 2020–2021 only.
- Profiles retain 92% of a full logistic model's gain over calendar year but only 22% of its gain over age and year (AUC 0.889 vs 0.904), and do not outperform a simple age–comorbidity rule (0.900).
- The data support 8–11 profiles without a unique optimum; *k* = 9 is the reference solution.
- Profiles and supervised models under-predict deaths among indigenous-language speakers (observed/expected 1.95).
- Seven of nine profiles are stable (bootstrap Jaccard ≥ 0.75, B = 500); fuzzy membership identifies unstable assignments (AUC 0.94).
- Significant spatial autocorrelation of high-risk profiles (Moran's *I* = 0.207, *p* = 0.001); 21 municipalities in FDR-corrected LISA clusters.

## Data and ethics

The study uses anonymized, publicly available surveillance data. No data are redistributed in this repository; the cohort is regenerated from the official source.

## Requirements

Google Colab (Python 3) with the preinstalled scientific stack (numpy, pandas, scikit-learn, scipy, matplotlib, statsmodels, geopandas). The notebooks install `esda`, `libpysal`, `mapclassify` and `pyarrow` when needed. See `requirements.txt` for running outside Colab.

## Citation

If you use this code, please cite the manuscript above and the archived release (see `CITATION.cff`). Cite the DOI that Zenodo assigns to release v1.1.0 (the earlier v.1.0.0, 10.5281/zenodo.25220525, does not reproduce the results).

## License

MIT License (see `LICENSE`).

## Figures in journal format

`figs_journal.py` redraws Figures 3–5 of the manuscript as vector files (Arial 8 pt, 174 mm) from the tables and labels written by the evaluation notebook.

## Reproducibility record

See `REPRODUCIBILITY.md` (environment, data cut-off dates, order of execution, differences from v.1.0.0) and `reproducibility_matrix.csv` (one row per table and figure, expected vs. obtained values), produced by `make_repro_matrix.py`.
