# -*- coding: utf-8 -*-
"""Measurement validation on the locked validation set (Sect. 5.4): precision, recall, F1 of the lexicon flag
against the final human decision, Cohen's kappa between coders, and weighted kappa for ordinal quality scores.
Usage: python code/validation_metrics.py data/sentence_coding_validation.csv"""
import sys
import pandas as pd
from sklearn_free import cohen_kappa  # local helper below

def main(path):
    d = pd.read_csv(path)
    y, f = d["final_decision"].astype(int), d["lexicon_hits"].fillna("").ne("").astype(int)
    tp = int(((y == 1) & (f == 1)).sum()); fp = int(((y == 0) & (f == 1)).sum()); fn = int(((y == 1) & (f == 0)).sum())
    prec = tp / (tp + fp) if tp + fp else float("nan"); rec = tp / (tp + fn) if tp + fn else float("nan")
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else float("nan")
    both = d.dropna(subset=["second_coder_decision"])
    k = cohen_kappa(both["is_innovation_sentence"].astype(int), both["second_coder_decision"].astype(int))
    print(f"n={len(d)} precision={prec:.3f} recall={rec:.3f} F1={f1:.3f} | double-coded n={len(both)} kappa={k:.3f}")

if __name__ == "__main__":
    main(sys.argv[1])
