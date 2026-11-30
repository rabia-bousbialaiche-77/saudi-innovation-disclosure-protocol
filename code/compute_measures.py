# -*- coding: utf-8 -*-
"""Step 2. Build the firm-year panel: ID, QUAL, Q and controls, lagged one year (Sect. 4.3 and 5 of the paper).
Inputs: data/firm_year.csv (filled data_templates/firm_year_template.csv). Output: data/panel.csv"""
import sys
import numpy as np
import pandas as pd

DIMS = ["score_QRD", "score_QPS", "score_QPR", "score_QIP", "score_QRE", "score_QOU"]

def build(df):
    df = df.sort_values(["firm_id", "fiscal_year"]).copy()
    assert df[DIMS].isin([0, 1, 2]).all().all(), "dimension scores must be 0, 1 or 2"
    df["ID"] = 100 * df["n_sentences_innovation"] / df["n_sentences_narrative"]
    df["QUAL"] = df[DIMS].sum(axis=1) / 12.0                       # fixed denominator
    df["VER_SHARE"] = np.where(df["n_sentences_innovation"] > 0, df["n_sentences_verifiable"] / df["n_sentences_innovation"], np.nan)
    df["Q"] = (df["market_value_equity"] + df["total_liabilities"]) / df["total_assets"]
    df["SIZE"] = np.log(df["total_assets"])
    df["ROA"] = df["net_income"] / df["avg_total_assets"]
    df["LEV"] = df["total_liabilities"] / df["total_assets"]
    df["CASH"] = df["cash_and_equivalents"] / df["total_assets"]
    df["LENGTH"] = np.log(df["n_words_narrative"])
    df["MB"] = np.where(df["book_equity"] > 0, df["market_value_equity"] / df["book_equity"], np.nan)
    lag = ["ID", "QUAL", "VER_SHARE", "SIZE", "ROA", "LEV", "CASH", "LENGTH", "report_available_by_year_end"]
    g = df.groupby("firm_id")
    for v in lag:
        df[f"L_{v}"] = g[v].shift(1)
    # the t-1 report must have been public before the end of year t (no look-ahead)
    gap = g["fiscal_year"].diff()
    df.loc[gap != 1, [f"L_{v}" for v in lag]] = np.nan
    return df

if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "data/firm_year.csv"
    out = sys.argv[2] if len(sys.argv) > 2 else "data/panel.csv"
    p = build(pd.read_csv(src))
    p.to_csv(out, index=False)
    print(f"panel written: {out} ({p['firm_id'].nunique()} firms, {len(p)} firm-years)")
