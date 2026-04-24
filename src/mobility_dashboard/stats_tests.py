"""Two-sample t-test helpers (SciPy-backed, UI-agnostic)."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy import stats


@dataclass(frozen=True, slots=True)
class TTestResult:
    """Immutable container for an independent two-sample t-test."""

    statistic: float
    pvalue: float
    n_within: int
    n_between: int


def run_two_sample_ttest(
    within_state: np.ndarray,
    between_states: np.ndarray,
) -> TTestResult:
    """
    Run Welch's t-test (unequal variances) on two independent samples.

    Returns a new immutable result; input arrays are not modified.
    """
    within = np.asarray(within_state, dtype=float)
    between = np.asarray(between_states, dtype=float)
    result = stats.ttest_ind(within, between, equal_var=False)
    return TTestResult(
        statistic=float(result.statistic),
        pvalue=float(result.pvalue),
        n_within=int(within.size),
        n_between=int(between.size),
    )
