"""Shared scoring so every clustering notebook is evaluated the same way."""

import time

import numpy as np
from sklearn.metrics import (adjusted_rand_score, calinski_harabasz_score,
                             davies_bouldin_score, silhouette_score)

from . import config


def shared_subsample(n_rows: int, size: int = None) -> np.ndarray:
    """Row indices of the subsample every O(n^2) model must use."""
    size = min(size or config.SUBSAMPLE_SIZE, n_rows)
    rng = np.random.default_rng(config.RANDOM_STATE)
    return np.sort(rng.choice(n_rows, size, replace=False))


def score_clustering(X, labels, name: str, runtime_s: float = None) -> dict:
    """Silhouette, Davies-Bouldin and Calinski-Harabasz, ignoring noise (-1)."""
    labels = np.asarray(labels)
    mask = labels != -1
    n_clusters = len(set(labels[mask]))
    result = {"model": name, "n_clusters": n_clusters,
              "noise_pct": float((~mask).mean() * 100), "runtime_s": runtime_s}
    if n_clusters >= 2:
        Xm, lm = X[mask], labels[mask]
        sample = min(10000, len(lm))
        result.update(
            silhouette=silhouette_score(Xm, lm, sample_size=sample,
                                        random_state=config.RANDOM_STATE),
            davies_bouldin=davies_bouldin_score(Xm, lm),
            calinski_harabasz=calinski_harabasz_score(Xm, lm),
        )
    return result


def timed_fit_predict(model, X):
    """Fit a clustering model and return (labels, seconds)."""
    start = time.time()
    labels = model.fit_predict(X)
    return labels, time.time() - start


def stability_ari(make_model, X, seeds=(0, 1, 2, 3, 4)) -> float:
    """Mean pairwise Adjusted Rand Index across random seeds (1.0 = fully stable)."""
    runs = [make_model(seed).fit_predict(X) for seed in seeds]
    scores = [adjusted_rand_score(runs[i], runs[j])
              for i in range(len(runs)) for j in range(i + 1, len(runs))]
    return float(np.mean(scores))
