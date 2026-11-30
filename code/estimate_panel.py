# -*- coding: utf-8 -*-
"""Step 3. Two-way fixed-effects estimation with firm-clustered standard errors (Eqs. 1–2 of the design):
  Q_it = a_i + l_t + b1 ID_i,t-1 + g'X_i,t-1 + e_it
  Q_it = a_i + l_t + b1 ID_i,t-1 + b2 QUAL_i,t-1 + g'X_i,t-1 + e_it
Results are reported before and after winsorising continuous financial variables at the 1st/99th percentiles
(QUAL is bounded and not winsorised), on a common sample. Usage: python code/estimate_panel.py data/panel.csv out_dir"""
import os, sys
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

CTRL = ["L_SIZE", "L_ROA", "L_LEV", "L_CASH", "L_LENGTH"]
WINS = ["Q", "L_ID", "L_SIZE", "L_ROA", "L_LEV", "L_CASH"]

def winsorize(df, cols, lo=0.01, hi=0.99):
    out, counts = df.copy(), {}
    for c in cols:
        a, b = out[c].quantile([lo, hi])
        counts[c] = int(((out[c] < a) | (out[c] > b)).sum())
        out[c] = out[c].clip(a, b)
    return out, counts

def fe(df, rhs):
    f = "Q ~ " + " + ".join(rhs) + " + C(firm_id) + C(fiscal_year)"
    return smf.ols(f, data=df).fit(cov_type="cluster", cov_kwds={"groups": df["firm_id"]})

def main(panel_csv, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    p = pd.read_csv(panel_csv)
    p = p[p["L_report_available_by_year_end"] == 1]
    sample = p.dropna(subset=["Q", "L_ID", "L_QUAL"] + CTRL).copy()          # common sample for both models
    pw, counts = winsorize(sample, WINS)
    rows = []
    for label, d in (("raw", sample), ("winsorised_1_99", pw)):
        for name, rhs in (("M1_intensity", ["L_ID"] + CTRL), ("M2_intensity_quality", ["L_ID", "L_QUAL"] + CTRL)):
            m = fe(d, rhs)
            for v in rhs:
                ci = m.conf_int().loc[v]
                rows.append([label, name, v, m.params[v], m.bse[v], m.pvalues[v], ci[0], ci[1], int(m.nobs), d["firm_id"].nunique(), d["fiscal_year"].nunique()])
    res = pd.DataFrame(rows, columns=["data", "model", "variable", "coef", "se_cluster_firm", "p_value", "ci_low", "ci_high", "n_obs", "n_firms", "n_years"])
    res.to_csv(os.path.join(out_dir, "fe_results.csv"), index=False)
    pd.Series(counts, name="n_winsorised").to_csv(os.path.join(out_dir, "winsorised_counts.csv"))
    print(res[res["variable"].isin(["L_ID", "L_QUAL"])].to_string(index=False))
    print("correlation ID–QUAL (lagged):", round(sample[["L_ID", "L_QUAL"]].corr().iloc[0, 1], 3))

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/panel.csv", sys.argv[2] if len(sys.argv) > 2 else "results")
