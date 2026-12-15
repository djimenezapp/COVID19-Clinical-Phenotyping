# Reproducibility record

This file documents how the results of the manuscript *Auditing unsupervised risk profiles in
public-health information systems: stability, uncertainty and subgroup calibration in Oaxaca, Mexico*
are regenerated, and how this release differs from the earlier release v.1.0.0.

## Environment of the reference run

| Item | Value |
|---|---|
| Python | 3.13.18 |
| Dependencies | `requirements.txt` (numpy 2.5.3, pandas 3.0.5, scipy 1.18.1, scikit-learn 1.9.1, matplotlib 3.11.2, statsmodels 0.15.0, pyarrow 26.0.1, geopandas 1.2.1, esda 2.10.0, libpysal 4.15.1) |
| Random seed | 42 (all resampling, permutations and initializations derive from it) |
| Hardware | two-core cloud instance |
| Run time | 37.9 minutes for the evaluation notebook (14 Dec 2026) |

## Data sources and cut-off dates

Open historical files of the Mexican surveillance system for viral respiratory disease
(Secretaría de Salud, Dirección General de Epidemiología):

| File | Last update in the file | Patients in the cohort |
|---|---|---|
| COVID19MEXICO2020 | 2021-10-31 | 30,557 |
| COVID19MEXICO2021 | 2022-08-09 | 53,905 |
| COVID19MEXICO2022 | 2023-06-01 | 67,764 |
| Total | | 152,226 |

Municipal boundaries: INEGI geostatistical framework (`limites_municipales_oaxaca.gpkg`).

## Order of execution

1. `Extraccion_COVID_Oaxaca.ipynb`: reads the three national files and writes the cohort
   (`covid_oaxaca_pacientes_confirmados.parquet`).
2. `Experimentos_Clustering_COVID_Oaxaca_v2.ipynb`: runs E0–E31 and writes every table (`tablas/T*.csv`),
   the supplementary figures (`figuras/F*.png|pdf`), the patient labels and the run configuration.
3. `figs_journal.py`: redraws Figures 3–5 of the manuscript in journal format from those outputs.
4. `make_repro_matrix.py`: compares the values printed in the manuscript with the outputs and writes
   `reproducibility_matrix.csv` (one row per table and figure of the manuscript and Online Resource 1).

Note on E28: after the reference run, E28 was changed from 499 to 999 permutations and to report
collapsed smoothing replicates separately. The updated cell was re-executed on its own with the same
inputs and seed; its outputs (`T52`, `T52b`) are the ones reported. A complete rerun of the
notebook with the updated cell is still to be recorded before the release.

## Result of the check (`reproducibility_matrix.csv`)

- 13 values compared directly with the manuscript: all match at the printed precision (cohort 152,226;
  9 profiles, 7 stable; global ARI 0.968; 253 of 500 refits for the 1,818-patient pattern;
  AUC 0.889 for profiles + year and 0.900 for the simple rule; O/E 1.95 (1.81–2.10) for speakers of
  Indigenous languages; nested-CV AUC 0.8885 vs 0.8887, p = 0.66; 12/9/2/2 local clusters;
  43.9 nominal detections under a common risk; 29 variables in the dictionary; Spearman ρ = 0.90).
- 35 tables and figures: output file present; values are read directly into the manuscript tables.
- 9 items are design records or diagrams with no computation; 1 comes from the extraction notebook.

## Differences from release v.1.0.0 (doi:10.5281/zenodo.25220525)

Release v.1.0.0 contains `Experimentos_Clustering_COVID_Oaxaca.ipynb` with sections E1–E7 only, the
extraction notebook and a short README. It predates the final design and **does not reproduce the
manuscript**:

- no ordinal age representation (R3) or age cut-points, so the profiles, stability and outcome
  results of E1–E7 differ from those reported;
- missing experiments: E0 (record flow and data dictionary), E8–E31 (supervised references, cluster-wise
  bootstrap, computational cost, extended sweep of k, dimensionality reduction, BIC robustness, DeLong
  comparisons, leakage and temporal checks, ablation, equity audit, B = 500 stability for k = 8–11,
  likelihood criteria, fuzzifier and cut-point sensitivity, prognostic gain, recalibration,
  leave-one-year-out, audit records, spatial null, subgroup differences, spatial blocks);
- missing tables: T03a, T18–T57 (and the final versions of T00–T17); missing figures: F01b, F09–F13;
- no `requirements.txt`, `CITATION.cff`, `figs_journal.py` or this record.

Release v.1.0.0 is kept as the record of the preliminary analysis (build–evaluate cycle 1–2).
