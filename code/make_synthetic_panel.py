# -*- coding: utf-8 -*-
"""SYNTHETIC data for testing the pipeline ONLY. The values are random numbers generated here; they are not
observations of any Saudi company and must never be reported as results. Output: test_outputs/firm_year_SYNTHETIC.csv"""
import os, sys
import numpy as np
import pandas as pd

def make(n_firms=40, years=range(2019, 2026), seed=7):
    rng = np.random.default_rng(seed); rows = []
    for i in range(n_firms):
        a = rng.normal(0, 0.3); ta = np.exp(rng.normal(8, 1.2))
        for y in years:
            ta *= np.exp(rng.normal(0.04, 0.08)); tl = ta * rng.uniform(0.2, 0.7)
            nar = int(rng.integers(300, 1500)); inn = int(rng.binomial(nar, rng.uniform(0.01, 0.08)))
            scores = rng.integers(0, 3, size=6)
            mve = ta * max(0.2, 1.2 + a + rng.normal(0, 0.25)) - tl * 0.5
            rows.append(dict(firm_id=f"SYN{i:03d}", tadawul_code=f"S{i:03d}", firm_name=f"Synthetic firm {i}", historical_sector="SYNTHETIC",
                             fiscal_year=y, report_available_by_year_end=1, n_words_narrative=nar * 22, n_sentences_narrative=nar,
                             n_sentences_innovation=inn, n_sentences_verifiable=int(inn * rng.uniform(0.1, 0.6)),
                             score_QRD=scores[0], score_QPS=scores[1], score_QPR=scores[2], score_QIP=scores[3], score_QRE=scores[4], score_QOU=scores[5],
                             market_value_equity=max(mve, ta * 0.1), total_assets=ta, total_liabilities=tl,
                             cash_and_equivalents=ta * rng.uniform(0.02, 0.2), net_income=ta * rng.normal(0.05, 0.04),
                             avg_total_assets=ta * 0.98, book_equity=ta - tl))
    return pd.DataFrame(rows)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "test_outputs/firm_year_SYNTHETIC.csv"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    make().to_csv(out, index=False); print("synthetic test data written:", out)
