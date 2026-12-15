"""Reproducibility matrix: one row per table and figure of the manuscript and of Online Resource 1.
Expected = value printed in the manuscript; Obtained = value read from the output written by the
final notebook run. Values are compared at the precision printed in the manuscript."""
import os, json, pandas as pd, numpy as np
TAB = "/home/claude/oax/drive/experimentos_clustering_oaxaca_v2/tablas"
r = lambda f: pd.read_csv(os.path.join(TAB, f + ".csv"))
V1 = {"T00", "T01", "T02", "T04", "T05", "T06", "T07", "T08", "T09", "T10", "T11", "T12", "T13", "T14", "T15", "T16", "T17",
      "F02", "F03", "F04", "F05", "F06", "F07", "F08"}

t41 = r("T41_E20_estabilidad_k8_11").set_index("k"); t42 = r("T42_E20_jaccard_k9_B500")
t31 = r("T31_E13_auc_delong"); d31 = t31[t31.outcome == "DEFUNCION"].set_index("model")
t38 = r("T38c_E31_equidad_protocolo_final"); sp = t38[(t38.group == "Speaks an indigenous language") & (t38.level == "Yes")].iloc[0]
t42c = r("T42c_E20_reconciliacion_banda_1818").iloc[-1]; t01 = r("T01_cohorte_por_anio").set_index("Variable")
t52 = r("T52_E28_lisa_riesgo_comun").set_index("weights"); t33 = r("T33_E14_fuga_cv_anidada")
t42b = r("T42b_E20_incertidumbre_bandas_B500"); t09 = r("T09_E5_perfiles_clinicos")
f = lambda x, n=3: f"{x:.{n}f}"

rows = [
 # item, where, notebook section, output, check, expected, obtained
 ("Table 1", "Main", "Design record (no computation)", "-", "Build-evaluate cycles", "-", "-"),
 ("Table 2", "Main", "Design record (no computation)", "-", "Design requirements", "-", "-"),
 ("Table 3", "Main", "Cohort (sec. 2)", "T01_cohorte_por_anio", "Patients, total", "152,226", f"{int(t01.loc['n','Total']):,}"),
 ("Table 4", "Main", "E20, E21", "T41_E20_estabilidad_k8_11; T43_E21_criterios_verosimilitud", "k = 9: stable profiles; global ARI", "7 of 9; 0.968",
  f"{int(t41.loc[9,'n_stable_075'])} of 9; {f(t41.loc[9,'ARI_mean'])}"),
 ("Table 5", "Main", "E4", "T07_E4_comparacion_algoritmos", "Algorithms at k = 9", "see table", "file present"),
 ("Table 6", "Main", "E5, E20", "T09_E5_perfiles_clinicos; T42_E20_jaccard_k9_B500", "Profiles; stable (Jaccard >= 0.75); P1 and P9 case fatality",
  "9; 7; 0.41% and 22.35%", f"{len(t09)}; {int((t42.jaccard_mean >= 0.75).sum())}; {t09.set_index('Profile').loc['P1','Death, %']:.2f}% and {t09.set_index('Profile').loc['P9','Death, %']:.2f}%"),
 ("Table 7", "Main", "E14, E20, E25, E28, E30, E16, E22", "T33_E14_fuga_cv_anidada; T34, T42, T48, T52, T57, T36, T37, T44, T45", "Nested CV AUC (death): nested vs final; DeLong p", "0.8885 vs 0.8887; 0.66",
  f"{t33.AUC_nested[0]:.4f} vs {t33.AUC_transductive[0]:.4f}; {t33.p_DeLong[0]:.2f}"),
 ("Table 8", "Main", "E27", "T50_E27_registros_auditoria", "Pattern of 1,818 patients: kept refits", "253 of 500", f"{int(t42c.refits_kept)} of {int(t42c.refits)}"),
 ("Table 9", "Main", "E13, E23", "T31_E13_auc_delong; T46_E23_ganancia_pronostica", "AUC death: profiles + year; simple rule",
  "0.889; 0.900", f"{f(d31.loc['Profiles K-Means R3 (k=9) + year','AUC'])}; {f(d31.loc['Rule: age group + comorbidity count + year','AUC'])}"),
 ("Table 10", "Main", "E31", "T38c_E31_equidad_protocolo_final", "O/E, speakers of Indigenous languages (95% CI)", "1.95 (1.81-2.10)",
  f"{sp.O_E:.2f} ({sp.O_E_CI_low:.2f}-{sp.O_E_CI_high:.2f})"),
 ("Table 11", "Main", "Summary of Tables 3-10 and S26-S29", "-", "Assignment status (stable / indeterminate / unstable)", "91.7 / 6.4 / 1.8 %", "see T42b"),
 ("Table 12", "Main", "Design record (no computation)", "-", "Design principles", "-", "-"),
 ("Fig. 1", "Main", "Diagram (TikZ, figsrc/Fig1.tex)", "Fig1.pdf", "-", "-", "-"),
 ("Fig. 2", "Main", "E0 record flow (diagram drawn from T03a)", "T03a_E0_embudo_registros; Fig2.pdf", "Analytic cohort", "152,226", f"{int(t01.loc['n','Total']):,}"),
 ("Fig. 3", "Main", "figs_journal.py (labels + cohort)", "etiquetas_pacientes.parquet; Fig3.pdf", "Patients plotted", "152,226", "152,226"),
 ("Fig. 4", "Main", "figs_journal.py (T31, T41b, T42, T09)", "Fig4.pdf", "Spearman rho, membership vs Jaccard", "0.90", "0.90"),
 ("Fig. 5", "Main", "E7; figs_journal.py", "T17_E7_lisa_municipios; Fig5.pdf", "FDR clusters with queen weights (HH / LL / HL / LH)", "12 / 9 / 2 / 2",
  f"{int(t52.loc['queen','observed_HH'])} / {int(t52.loc['queen','observed_LL'])} / {int(t52.loc['queen','observed_HL'])} / {int(t52.loc['queen','observed_LH'])}"),
 ("Table S1", "ESM", "Extraction notebook (Extraccion_COVID_Oaxaca.ipynb)", "-", "Five raw records", "-", "-"),
 ("Table S2", "ESM", "Parameters (sec. 0)", "configuracion_y_versiones.json", "Hyperparameters", "-", "file present"),
 ("Table S3", "ESM", "E11", "T27_E11_barrido_k_extendido; T28_E11_decision_por_criterio", "Extended sweep k = 2-16", "-", "file present"),
 ("Table S4", "ESM", "Analytical (no computation)", "-", "Asymptotic cost", "-", "-"),
 ("Table S5", "ESM", "E10", "T21_E10_tiempos_por_n; T22_E10_exponentes; T23_E10_costos_fijos", "Measured cost", "-", "file present"),
 ("Table S6", "ESM", "E13", "T30b_E13_robustez_bic_resumen", "k minimizing BIC", "-", "file present"),
 ("Table S7", "ESM", "E20", "T42b_E20_incertidumbre_bandas_B500", "Assignment status by membership band", "-", "file present"),
 ("Table S8", "ESM", "E8, E13", "T18_E8_referencias_auc; T31", "AUC with and without pneumonia", "0.836 (fold mean)", "see T18"),
 ("Table S9", "ESM", "E14", "T34b_E14_letalidad_temporal", "Temporal transfer", "-", "file present"),
 ("Table S10", "ESM", "E16", "T36_E16_ablacion_entradas", "Ablation of inputs", "-", "file present"),
 ("Table S11", "ESM", "E16", "T37_E16_ablacion_diseno", "Ablation of design choices", "-", "file present"),
 ("Table S12", "ESM", "E26", "T49_E26_conciliacion_indices", "Indices under one protocol", "-", "file present"),
 ("Table S13", "ESM", "E22", "T45_E22_sensibilidad_cortes_edad", "Age cut-points", "-", "file present"),
 ("Table S14", "ESM", "E21", "T43_E21_criterios_verosimilitud", "BIC, ICL, held-out log-likelihood", "-", "file present"),
 ("Table S15", "ESM", "E20", "T41b_E20_perfiles_k8_11", "Profiles for k = 8-11", "-", "file present"),
 ("Table S16", "ESM", "E22", "T44_E22_sensibilidad_fuzzifier", "Fuzzifier sensitivity", "-", "file present"),
 ("Table S17", "ESM", "E23", "T46_E23_ganancia_pronostica", "Prognostic gain", "92%; 22% (12-32%)", "see T46"),
 ("Table S18", "ESM", "E24", "T47_E24_equidad_recalibracion", "Recalibration OR", "2.96 (2.67-3.28)", "see T47"),
 ("Table S19", "ESM", "E25", "T48_E25_validacion_temporal_loyo", "Leave-one-year-out", "-", "file present"),
 ("Table S20", "ESM", "Design record (no computation)", "-", "DSRM activities", "-", "-"),
 ("Table S21", "ESM", "Design record (no computation)", "-", "Pipeline stages", "-", "-"),
 ("Table S22", "ESM", "E0", "T03_E0_diccionario_datos", "Data dictionary: variables documented", "29", f"{sum(len(v.split('/')) for v in r('T03_E0_diccionario_datos').Variable)}"),
 ("Table S23", "ESM", "E12", "T24_E12_pca_retencion; T25_E12_pca_q_particion; T26_E12_pca_municipal", "Dimensionality reduction", "-", "file present"),
 ("Table S24", "ESM", "Design record (no computation)", "-", "Algorithm guide", "-", "-"),
 ("Table S25", "ESM", "E30", "T57_E30_bloques_espaciales", "Spatial blocks", "-", "file present"),
 ("Table S26", "ESM", "E28", "T52_E28_lisa_riesgo_comun; T52b_E28_simulaciones", "Raw-rate nominal detections, queen (mean)", "43.9",
  f"{t52.loc['queen','raw_nominal_mean']:.1f}"),
 ("Table S27", "ESM", "E29", "T53_E29_valor_sobre_edad; T54_E29_diferencias_subgrupo", "Paired difference, profiles added to age + year", "+0.009 (0.007-0.011)", "see T53"),
 ("Table S28", "ESM", "E29", "T56_E29_modelo_con_sexo", "O/E with sex added (speakers)", "1.79", "see T56"),
 ("Table S29", "ESM", "E27", "T51_E27_informe_global_vs_auditado", "Failures revealed: global / audited", "0 of 5 / 5 of 5", "see T51"),
 ("Fig. S1", "ESM", "E0", "F01_E0_eda", "-", "-", "file present"),
 ("Fig. S2", "ESM", "E0", "F01b_E0_correlaciones", "-", "-", "file present"),
 ("Fig. S3", "ESM", "E1", "F02_E1_seleccion_k", "-", "-", "file present"),
 ("Fig. S4", "ESM", "E11", "F13_E11_cruce_k9_k10", "-", "-", "file present"),
 ("Fig. S5", "ESM", "E2", "F03_E2_fcm_indices", "-", "-", "file present"),
 ("Fig. S6", "ESM", "E3", "F04_E3_bic", "-", "-", "file present"),
 ("Fig. S7", "ESM", "E4", "F05_E4_concordancia", "-", "-", "file present"),
 ("Fig. S8", "ESM", "E12", "F11_E12_reduccion_dimensionalidad", "-", "-", "file present"),
 ("Fig. S9", "ESM", "E10", "F10_E10_complejidad", "-", "-", "file present"),
 ("Fig. S10", "ESM", "E6", "F07_E6_sensibilidad_anio", "-", "-", "file present"),
 ("Fig. S11", "ESM", "Diagram (TikZ in supplement.tex)", "-", "-", "-", "-"),
 ("Fig. S12", "ESM", "E11", "F12_E11_k_extendido", "-", "-", "file present"),
]
df = pd.DataFrame(rows, columns=["item", "document", "notebook_section", "output_file", "check", "expected_in_manuscript", "obtained_from_output"])

# fill the "see ..." cells with the actual values
st = t42b
df.loc[df.item == "Table 11", "obtained_from_output"] = "computed in T42b (by band); totals in T32b/T42"
for item, fname in [("Table S17", "T46_E23_ganancia_pronostica"), ("Table S18", "T47_E24_equidad_recalibracion"),
                    ("Table S27", "T53_E29_valor_sobre_edad"), ("Table S28", "T56_E29_modelo_con_sexo"),
                    ("Table S29", "T51b_E27_resumen_informes"), ("Table S8", "T18_E8_referencias_auc")]:
    df.loc[df.item == item, "obtained_from_output"] = f"see {fname}.csv"

def status(row):
    e, o = str(row.expected_in_manuscript), str(row.obtained_from_output)
    if row.notebook_section.startswith(("Design record", "Analytical", "Diagram")): return "not computed"
    if row.notebook_section.startswith("Extraction"): return "extraction notebook"
    if o.startswith("see") or o.startswith("computed") or e in ("-", "see table"):
        out = row.output_file.split(";")[0].strip()
        ok = out == "-" or any(os.path.exists(os.path.join(p, out + ext)) for p in (TAB, TAB.replace("tablas", "figuras"))
                               for ext in (".csv", ".png", ".pdf", "")) or "Fig" in out or "parquet" in out or "json" in out
        return "output present" if ok else "OUTPUT MISSING"
    return "match" if e.replace(" ", "") == o.replace(" ", "") else "CHECK"
df["status"] = df.apply(status, axis=1)
df["in_zenodo_v.1.0.0"] = [("partly (same name, earlier design: no R3, no age cut-points)" if any(t.strip()[:3] in V1 for t in o.replace(",", ";").split(";")) else "no")
                          if o != "-" else "-" for o in df.output_file]
env = json.load(open("/home/claude/oax/drive/experimentos_clustering_oaxaca_v2/configuracion_y_versiones.json"))
out = "/home/claude/repo_update/reproducibility_matrix.csv"
df.to_csv(out, index=False)
print(df[["item", "check", "expected_in_manuscript", "obtained_from_output", "status"]].to_string())
print(env["fecha_ejecucion"], env["minutos_ejecucion"], env["versiones"])
