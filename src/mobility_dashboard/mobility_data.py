"""Synthetic mobility score generators for teaching demos."""

from __future__ import annotations

import numpy as np

WITHIN_STATE_LABEL = "Relocated Within State"
BETWEEN_STATES_LABEL = "Relocated Between States"


def generate_mock_mobility_scores(
    n_within: int,
    n_between: int,
    *,
    seed: int | None = 42,
    within_mean: float = 68.0,
    between_mean: float = 52.0,
    within_std: float = 9.0,
    between_std: float = 11.0,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Produce two independent mock arrays of "mobility scores" (0–100-ish scale).

    Defaults create a plausible gap: within-state movers score higher on average.
    """
    if n_within < 2 or n_between < 2:
        raise ValueError("Each group needs at least 2 observations for a t-test.")

    rng = np.random.default_rng(seed)
    within_scores = rng.normal(within_mean, within_std, size=n_within)
    between_scores = rng.normal(between_mean, between_std, size=n_between)
    return within_scores, between_scores
