"""Unit tests for two-sample t-test wrapper."""

from __future__ import annotations

from dataclasses import FrozenInstanceError

import numpy as np
import pytest
from scipy import stats

from mobility_dashboard.stats_tests import TTestResult, run_two_sample_ttest


def test_result_is_frozen_dataclass() -> None:
    rng = np.random.default_rng(0)
    a = rng.normal(0.0, 1.0, size=30)
    b = rng.normal(1.0, 1.0, size=30)
    result = run_two_sample_ttest(a, b)
    assert isinstance(result, TTestResult)
    with pytest.raises(FrozenInstanceError):
        result.pvalue = 0.1  # type: ignore[misc]


def test_matches_scipy_ttest_ind_welch() -> None:
    rng = np.random.default_rng(7)
    within = rng.normal(65.0, 8.0, size=120)
    between = rng.normal(58.0, 10.0, size=95)
    ours = run_two_sample_ttest(within, between)
    ref = stats.ttest_ind(within, between, equal_var=False)
    assert ours.statistic == pytest.approx(float(ref.statistic))
    assert ours.pvalue == pytest.approx(float(ref.pvalue))
    assert ours.n_within == 120
    assert ours.n_between == 95


def test_well_separated_groups_small_pvalue() -> None:
    rng = np.random.default_rng(3)
    high = rng.normal(90.0, 1.5, size=80)
    low = rng.normal(40.0, 1.5, size=80)
    result = run_two_sample_ttest(high, low)
    assert result.pvalue < 0.001


def test_same_distribution_typically_not_significant_at_005() -> None:
    rng = np.random.default_rng(11)
    base = rng.normal(60.0, 6.0, size=400)
    a = rng.normal(60.0, 6.0, size=400)
    b = rng.normal(60.0, 6.0, size=400)
    result = run_two_sample_ttest(a, b)
    assert result.pvalue > 0.05
