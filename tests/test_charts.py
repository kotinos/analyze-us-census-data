"""Integration-style tests for Plotly figure builder."""

from __future__ import annotations

import numpy as np
import plotly.graph_objects as go

from mobility_dashboard.charts import build_mobility_box_figure


def test_box_figure_has_two_box_traces() -> None:
    rng = np.random.default_rng(0)
    within = rng.normal(60.0, 5.0, size=25)
    between = rng.normal(55.0, 6.0, size=30)
    fig = build_mobility_box_figure(within, between)
    assert isinstance(fig, go.Figure)
    box_traces = [t for t in fig.data if t.type == "box"]
    assert len(box_traces) == 2
