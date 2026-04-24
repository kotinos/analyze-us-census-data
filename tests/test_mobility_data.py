"""Tests for mock mobility score generation."""

from __future__ import annotations

import numpy as np
import pytest

from mobility_dashboard.mobility_data import generate_mock_mobility_scores


def test_shapes_and_reproducible_with_seed() -> None:
    w, b = generate_mock_mobility_scores(50, 40, seed=123)
    assert w.shape == (50,)
    assert b.shape == (40,)

    w2, b2 = generate_mock_mobility_scores(50, 40, seed=123)
    assert np.array_equal(w, w2)
    assert np.array_equal(b, b2)


def test_different_seed_changes_data() -> None:
    w1, _ = generate_mock_mobility_scores(30, 30, seed=1)
    w2, _ = generate_mock_mobility_scores(30, 30, seed=2)
    assert not np.array_equal(w1, w2)


def test_rejects_too_small_sample_sizes() -> None:
    with pytest.raises(ValueError):
        generate_mock_mobility_scores(1, 30, seed=0)
    with pytest.raises(ValueError):
        generate_mock_mobility_scores(30, 1, seed=0)
