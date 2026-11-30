# -*- coding: utf-8 -*-
"""Small dependency-free agreement statistics."""
import numpy as np

def cohen_kappa(a, b, weights=None):
    a, b = np.asarray(a), np.asarray(b)
    cats = np.union1d(a, b); k = len(cats); idx = {c: i for i, c in enumerate(cats)}
    O = np.zeros((k, k))
    for x, y in zip(a, b):
        O[idx[x], idx[y]] += 1
    O /= O.sum()
    E = np.outer(O.sum(1), O.sum(0))
    if weights is None:
        W = 1 - np.eye(k)
    else:                                   # "linear" or "quadratic" for ordinal quality scores
        i, j = np.meshgrid(range(k), range(k), indexing="ij")
        W = np.abs(i - j) / (k - 1) if weights == "linear" else ((i - j) / (k - 1)) ** 2
    return 1 - (W * O).sum() / (W * E).sum()
