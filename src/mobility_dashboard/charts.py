"""Plotly visualizations for mobility distributions."""

from __future__ import annotations

import numpy as np
import plotly.graph_objects as go

from mobility_dashboard.mobility_data import BETWEEN_STATES_LABEL, WITHIN_STATE_LABEL

_PALETTE = ("#2E86AB", "#E94F37")


def build_mobility_box_figure(
    within_state: np.ndarray,
    between_states: np.ndarray,
) -> go.Figure:
    """Side-by-side box plots for the two relocation groups."""
    within = np.asarray(within_state, dtype=float)
    between = np.asarray(between_states, dtype=float)

    fig = go.Figure()
    fig.add_trace(
        go.Box(
            y=within,
            name=WITHIN_STATE_LABEL,
            marker_color=_PALETTE[0],
        )
    )
    fig.add_trace(
        go.Box(
            y=between,
            name=BETWEEN_STATES_LABEL,
            marker_color=_PALETTE[1],
        )
    )

    fig.update_layout(
        title={
            "text": "Distribution of mock mobility scores",
            "x": 0.5,
            "xanchor": "center",
        },
        yaxis_title="Mobility score (synthetic)",
        xaxis_title="How people moved",
        legend_title_text="Move type",
        template="plotly_white",
        font=dict(family="Inter, Segoe UI, sans-serif", size=14),
        margin=dict(l=56, r=32, t=72, b=56),
        showlegend=True,
    )
    fig.update_yaxes(rangemode="tozero")
    return fig
