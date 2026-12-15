"""Figures 3-5 of the manuscript in journal format (Springer: vector, Arial/Helvetica, 8 pt,
174 mm width, no figure titles inside the files, patterns in addition to colour).
Reads only files written by the evaluation notebook."""
import os, sys, numpy as np, pandas as pd, geopandas as gpd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
from scipy.stats import spearmanr

BASE = "/home/claude/oax/drive"; SAL = f"{BASE}/experimentos_clustering_oaxaca_v2"; TAB = f"{SAL}/tablas"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/paper5"
MM = 1 / 25.4; W = 174 * MM
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Liberation Sans", "Helvetica"],
    "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "legend.fontsize": 7, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6, "lines.linewidth": 0.8,
    "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "none", "savefig.dpi": 600})

def save(fig, name):
    for ext in ("pdf", "eps"):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"), bbox_inches="tight", pad_inches=0.02)
    fig.savefig(os.path.join(OUT, f"{name}.png"), bbox_inches="tight", pad_inches=0.02, dpi=300)
    plt.close(fig)

# ---------------- data ----------------
d = pd.read_parquet(f"{BASE}/procesados/covid_oaxaca_pacientes_confirmados.parquet")
d = d[d.ANIO.astype(int).isin([2020, 2021, 2022])]
lab = pd.read_parquet(f"{SAL}/etiquetas_pacientes.parquet")[["ID_REGISTRO", "PERFIL", "FCM_MAX"]]
d = d.merge(lab, on="ID_REGISTRO", how="inner")
assert len(d) == 152226
COMORB = ["DIABETES", "EPOC", "ASMA", "INMUSUPR", "HIPERTENSION", "OTRA_COM", "CARDIOVASCULAR", "OBESIDAD", "RENAL_CRONICA", "TABAQUISMO"]
ETIQ = {"DIABETES": "Diabetes", "EPOC": "COPD", "ASMA": "Asthma", "INMUSUPR": "Immunosuppression", "HIPERTENSION": "Hypertension",
        "OTRA_COM": "Other comorbidity", "CARDIOVASCULAR": "Cardiovascular disease", "OBESIDAD": "Obesity",
        "RENAL_CRONICA": "Chronic kidney disease", "TABAQUISMO": "Smoking", "NEUMONIA": "Pneumonia"}
for c in COMORB + ["NEUMONIA", "UCI", "INTUBADO"]:
    d[c] = d[c].astype(float).fillna(0)
d["EDAD"] = d.EDAD.astype(float).clip(0, 100)
d["GRUPO_EDAD"] = pd.cut(d.EDAD, [-1, 17, 39, 49, 59, 69, 200], labels=["0-17", "18-39", "40-49", "50-59", "60-69", "70+"])
P = [f"P{i}" for i in range(1, 10)]

def wilson(s, n, z=1.96):
    p = s / n; den = 1 + z ** 2 / n; c = (p + z ** 2 / (2 * n)) / den; h = z * np.sqrt(p * (1 - p) / n + z ** 2 / (4 * n ** 2)) / den
    return c - h, c + h

# ---------------- Fig. 3: profiles ----------------
prev = d.groupby("PERFIL")[COMORB + ["NEUMONIA"]].mean().loc[P] * 100
edad = pd.crosstab(d.PERFIL, d.GRUPO_EDAD, normalize="index").loc[P] * 100
mat = pd.concat([edad.T.rename(index=lambda s: f"Age {s}".replace("-", "–")), prev.T.rename(index=ETIQ)])
fig = plt.figure(figsize=(W, 92 * MM))
gs = fig.add_gridspec(1, 3, width_ratios=[1.35, 1.05, 0.85], wspace=0.42)
ax = fig.add_subplot(gs[0])
im = ax.imshow(mat.values, cmap="YlOrRd", vmin=0, vmax=100, aspect="auto")
ax.set_yticks(range(len(mat))); ax.set_yticklabels(mat.index, fontsize=6.5)
ax.set_xticks(range(9)); ax.set_xticklabels(P, fontsize=6.5); ax.tick_params(length=0)
ax.axhline(len(edad.columns) - 0.5, color="black", lw=0.8)
for s in ax.spines.values(): s.set_visible(False)
for i in range(mat.shape[0]):
    for j in range(9):
        v = mat.values[i, j]
        ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=5.5, color="white" if v > 60 else "black")
cb = fig.colorbar(im, ax=ax, shrink=0.55, pad=0.03, aspect=25); cb.ax.tick_params(labelsize=6, width=0.5); cb.outline.set_linewidth(0.5)
cb.set_label("% of profile", fontsize=6.5)
ax.set_title("(a) Composition", pad=4)

ax = fig.add_subplot(gs[1]); wb = 0.8 / 4
sty = [("HOSPITALIZADO", "Hospitalization", "#4C72B0", ""), ("UCI", "ICU admission", "#DD8452", "////"),
       ("INTUBADO", "Intubation", "#55A868", "...."), ("DEFUNCION", "Death", "#C44E52", "xxxx")]
plt.rcParams["hatch.linewidth"] = 0.4
for i, (c, l, col, h) in enumerate(sty):
    r = d.groupby("PERFIL")[c].agg(["sum", "count"]).loc[P]; p = r["sum"] / r["count"] * 100
    lo, hi = wilson(r["sum"].values, r["count"].values)
    ax.bar(np.arange(9) + (i - 1.5) * wb, p, wb, label=l, color=col, hatch=h, edgecolor="white", linewidth=0.2,
           yerr=[p - lo * 100, hi * 100 - p], capsize=0.8, error_kw={"lw": 0.5, "capthick": 0.5})
ax.set_xticks(range(9)); ax.set_xticklabels(P, fontsize=6.5); ax.set_ylabel("Patients with outcome (%)")
ax.legend(frameon=False, loc="upper left", handlelength=1.2, borderaxespad=0.2)
ax.set_title("(b) Outcomes (95% CI)", pad=4)

ax = fig.add_subplot(gs[2])
bp = ax.boxplot([d.loc[d.PERFIL == p, "FCM_MAX"] for p in P], tick_labels=P, showfliers=False, widths=0.6,
                medianprops={"color": "#C44E52", "lw": 1}, boxprops={"lw": 0.6}, whiskerprops={"lw": 0.6}, capprops={"lw": 0.6})
ax.axhline(1 / 9, ls="--", c="gray", lw=0.6); ax.text(9.4, 1 / 9 + 0.015, "1/k", fontsize=6, color="gray", ha="right")
ax.set_ylabel("Maximum FCM membership"); ax.tick_params(axis="x", labelsize=5.8, rotation=90); ax.set_ylim(0, 1.04)
ax.set_title("(c) Assignment certainty", pad=4)
save(fig, "Fig3")

# ---------------- Fig. 4: utility, stability and certainty ----------------
t31 = pd.read_csv(f"{TAB}/T31_E13_auc_delong.csv"); t41b = pd.read_csv(f"{TAB}/T41b_E20_perfiles_k8_11.csv")
t42 = pd.read_csv(f"{TAB}/T42_E20_jaccard_k9_B500.csv"); t09 = pd.read_csv(f"{TAB}/T09_E5_perfiles_clinicos.csv")
fig = plt.figure(figsize=(W, 62 * MM))
gs = fig.add_gridspec(1, 3, width_ratios=[1.3, 1, 1], wspace=0.45)
ax = fig.add_subplot(gs[0])
etq = {"Year only": "Year only", "Age + year": "Age + year", "Rule: age group + comorbidity count + year": "Rule: age group\n+ comorb. count",
       "Full logistic: age + 10 comorbidities + year": "Full logistic", "Profiles K-Means R3 (k=9) + year": "Profiles (k = 9)",
       "Profiles K-Means R3 (k=9) + age + year": "Profiles + age"}
mods = list(t31.model.unique()); Y = np.arange(len(mods))[::-1]
for off, out, l, col, h in [(0.19, "DEFUNCION", "Death", "#C44E52", ""), (-0.19, "HOSPITALIZADO", "Hospitalization", "#4C72B0", "////")]:
    t = t31[t31.outcome == out].set_index("model").loc[mods]
    ax.barh(Y + off, t.AUC, height=0.36, color=col, hatch=h, edgecolor="white", linewidth=0.2, label=l,
            xerr=[t.AUC - t.CI_low, t.CI_high - t.AUC], error_kw={"lw": 0.5, "capthick": 0.5}, capsize=1)
    for yy, v in zip(Y + off, t.AUC): ax.text(v + 0.006, yy, f"{v:.3f}", va="center", fontsize=5.8)
ax.set_yticks(Y); ax.set_yticklabels([etq.get(m, m) for m in mods], fontsize=6.5); ax.set_xlim(0.65, 0.95)
ax.set_xlabel("Out-of-fold AUC (95% CI)")
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.45, -0.2), ncol=2, handlelength=1.2)
ax.set_title("(a) Prognostic information", pad=4)

ax = fig.add_subplot(gs[1])
for k in [8, 9, 10, 11]:
    g = t41b[t41b.k == k]; x = np.full(len(g), k) + np.linspace(-0.2, 0.2, len(g)); st = g.jaccard_mean >= 0.75
    ax.scatter(x[st], g.jaccard_mean[st], s=g.size_pct[st] * 3 + 6, c="#55A868", edgecolor="white", linewidth=0.3, alpha=0.9)
    ax.scatter(x[~st], g.jaccard_mean[~st], s=g.size_pct[~st] * 3 + 6, facecolor="white", edgecolor="#C44E52", linewidth=0.8, marker="s")
    ax.text(k, 1.05, f"{int(st.sum())}/{k}\n{g.loc[st, 'size_pct'].sum():.0f}%", ha="center", fontsize=5.8)
ax.axhline(0.75, ls=":", c="gray", lw=0.6)
ax.set_xticks([8, 9, 10, 11]); ax.set_ylim(0.2, 1.15); ax.set_xlim(7.5, 11.5)
ax.set_xlabel("Number of profiles (k)"); ax.set_ylabel("Mean bootstrap Jaccard")
ax.legend(handles=[Line2D([], [], marker="o", ls="", color="#55A868", ms=4, label="Stable (≥ 0.75)"),
                   Line2D([], [], marker="s", ls="", mfc="white", mec="#C44E52", ms=4, label="Not stable")],
          frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2, handletextpad=0.2, columnspacing=0.8)
ax.set_title("(b) Stability, k = 8–11", pad=4)

ax = fig.add_subplot(gs[2])
memb = d.groupby("PERFIL").FCM_MAX.mean().rename("memb")
m = t42.merge(t09[["Profile", "n"]], left_on="profile", right_on="Profile").merge(memb, left_on="profile", right_index=True)
ax.errorbar(m.memb, m.jaccard_mean, yerr=[m.jaccard_mean - m.CI_low, m.CI_high - m.jaccard_mean], fmt="none", ecolor="#BBBBBB", lw=0.6, zorder=1)
ax.scatter(m.memb, m.jaccard_mean, s=m.n / m.n.max() * 90 + 8, alpha=0.75, c="#8172B2", edgecolor="white", linewidth=0.3, zorder=2)
off = {"P1": (-4, -9), "P2": (3, 3), "P3": (-12, 3), "P4": (4, -6), "P5": (4, -7), "P6": (-11, 4), "P7": (4, -3), "P8": (-12, -9), "P9": (4, -3)}
for _, r in m.iterrows():
    ax.annotate(r.profile, (r.memb, r.jaccard_mean), xytext=off.get(r.profile, (4, -4)), textcoords="offset points", fontsize=6)
rho = spearmanr(m.memb, m.jaccard_mean)[0]
ax.axhline(0.75, ls=":", c="gray", lw=0.6)
ax.text(0.97, 0.04, f"Spearman ρ = {rho:.2f}", transform=ax.transAxes, ha="right", fontsize=6.5)
ax.set_xlabel("Mean maximum FCM membership"); ax.set_ylabel("Bootstrap Jaccard (95% interval)")
ax.set_title("(c) Certainty vs. stability", pad=4)
save(fig, "Fig4")

# ---------------- Fig. 5: maps ----------------
lim = gpd.read_file(f"{BASE}/insumos/limites_municipales_oaxaca.gpkg")
lim = lim[lim.CVEGEO.str.startswith("20")].to_crs(6372)   # Mexico ITRF2008 / LCC, metres
lim["geometry"] = lim.geometry.simplify(120, preserve_topology=True)   # 120 m: invisible at print size
mun = pd.read_csv(f"{TAB}/T17_E7_lisa_municipios.csv", dtype={"CVEGEO": str})
g = lim.merge(mun.drop(columns=["CVE_ENT", "CVE_MUN", "NOM_MUN"]), on="CVEGEO", how="left")
fig, axs = plt.subplots(2, 2, figsize=(W, 128 * MM)); a = axs.ravel()
fig.subplots_adjust(wspace=0.04, hspace=0.32)
def cbar(ax, mappable, label):
    cb = fig.colorbar(mappable, ax=ax, orientation="horizontal", fraction=0.05, pad=0.0, aspect=35, shrink=0.75)
    cb.set_label(label, fontsize=6.5); cb.ax.tick_params(labelsize=6, width=0.5, length=2); cb.outline.set_linewidth(0.4)
def plot_var(ax, col, cmap, label, vals=None):
    v = g[col] if vals is None else vals
    g.assign(_v=v).plot("_v", ax=ax, cmap=cmap, edgecolor="white", linewidth=0.05,
                        missing_kwds={"color": "white", "edgecolor": "#bbbbbb", "hatch": "////", "linewidth": 0.1})
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(np.nanmin(v), np.nanmax(v))); cbar(ax, sm, label)
plot_var(a[0], "n", "Blues", "Confirmed patients (log10)", np.log10(g.n.where(g.n > 0)))
a[0].set_title("(a) Confirmed patients")
plot_var(a[1], "cfr_eb", "Reds", "Case fatality, EB-smoothed (%)", g.cfr_eb * 100); a[1].set_title("(b) Case fatality")
plot_var(a[2], "prop_high_eb", "YlOrRd", "High-risk profiles P5–P9, EB-smoothed (%)", g.prop_high_eb * 100)
a[2].set_title("(c) High-risk profiles")
col = {"HH": ("#d7191c", ""), "LL": ("#2c7bb6", ""), "HL": ("#fdae61", "////"), "LH": ("#abd9e9", "////"), "ns": ("#eeeeee", "")}
nm = {"HH": "High–high", "LL": "Low–low", "HL": "High–low", "LH": "Low–high", "ns": "Not significant"}
v = g["lisa_prop_high_eb_fdr"].fillna("none")
g[v == "none"].plot(ax=a[3], color="white", edgecolor="#bbbbbb", linewidth=0.1, hatch="////")
for c, (cc, h) in col.items():
    s = g[v == c]
    if len(s): s.plot(ax=a[3], color=cc, edgecolor="black" if c != "ns" else "white", linewidth=0.15 if c != "ns" else 0.05, hatch=h)
hand = [Patch(facecolor=col[c][0], hatch=col[c][1], edgecolor="black" if c != "ns" else "#cccccc", linewidth=0.3,
              label=f"{nm[c]} ({int((v == c).sum())})") for c in col]
hand.append(Patch(facecolor="white", hatch="////", edgecolor="#bbbbbb", linewidth=0.3, label=f"No patients ({int((v == 'none').sum())})"))
a[3].legend(handles=hand, loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=3, frameon=False, fontsize=6,
            handlelength=1.4, columnspacing=0.8)
a[3].set_title("(d) Local clusters of (c), FDR 5%")
# scale bar and north arrow on (a)
x0, y0, x1, y1 = g.total_bounds
for ax in a:
    ax.set_axis_off(); ax.set_xlim(x0 - 5e3, x1 + 5e3); ax.set_ylim(y0 - 5e3, y1 + 5e3); ax.set_aspect("equal")
ax = a[0]; L = 100e3; bx, by = x0 + 10e3, y0 + 8e3
ax.plot([bx, bx + L], [by, by], color="black", lw=1.2, solid_capstyle="butt")
ax.text(bx + L / 2, by + 6e3, "100 km", ha="center", fontsize=6)
ax.annotate("N", xy=(x1 - 25e3, y1 - 10e3), xytext=(x1 - 25e3, y1 - 60e3), ha="center", fontsize=7, fontweight="bold",
            arrowprops={"arrowstyle": "-|>", "lw": 0.8, "color": "black"})
save(fig, "Fig5")
print("ok", OUT)
