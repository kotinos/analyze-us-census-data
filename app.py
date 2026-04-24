"""
Streamlit dashboard: Welch t-test on synthetic within-state vs between-state mobility scores.
Run: pip install -e . && streamlit run app.py
"""

from __future__ import annotations

import streamlit as st
from scipy import stats

from mobility_dashboard.charts import build_mobility_box_figure
from mobility_dashboard.mobility_data import (
    BETWEEN_STATES_LABEL,
    WITHIN_STATE_LABEL,
    generate_mock_mobility_scores,
)
from mobility_dashboard.stats_tests import run_two_sample_ttest

ALPHA = 0.05

st.set_page_config(
    page_title="Mobility comparison",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("Did two groups move “the same,” or differently?")
st.caption(
    "This page uses **synthetic scores** (not real Census microdata) to show how a "
    "statistical test summarizes two groups on one number line."
)

with st.sidebar:
    st.header("Mock data controls")
    seed = st.number_input("Random seed", min_value=0, max_value=999_999, value=42, step=1)
    n_within = st.slider("Sample size — within state", min_value=30, max_value=500, value=220, step=10)
    n_between = st.slider("Sample size — between states", min_value=30, max_value=500, value=200, step=10)
    gap = st.slider(
        "Typical score gap (within minus between)",
        min_value=-15.0,
        max_value=25.0,
        value=16.0,
        step=0.5,
        help="Shifts the between-state mean down as gap increases (within-state mean stays fixed).",
    )
    within_mean = 68.0
    between_mean = float(within_mean - gap)

within_scores, between_scores = generate_mock_mobility_scores(
    n_within,
    n_between,
    seed=int(seed),
    within_mean=within_mean,
    between_mean=between_mean,
)

ttest = run_two_sample_ttest(within_scores, between_scores)

st.markdown(
    """
**How to read this page**

- Two groups: people who **relocated within the same state** vs **between states**.
- The chart shows how spread out each group’s **made-up mobility scores** are.
- The colored banner states whether the gap is **strong enough to call “real”** for this demo,
  using the usual rule **p < 0.05**.
"""
)

m1, m2, m3, m4 = st.columns(4)
m1.metric("Average (within state)", f"{float(within_scores.mean()):.1f}")
m2.metric("Average (between states)", f"{float(between_scores.mean()):.1f}")
m3.metric("p-value", f"{ttest.pvalue:.4f}")
m4.metric("Welch t-statistic", f"{ttest.statistic:.2f}")

st.divider()

if ttest.pvalue < ALPHA:
    st.success(
        f"**Statistically significant difference (p = {ttest.pvalue:.4f} < {ALPHA}).** "
        "In this synthetic sample, the two groups’ average scores are far enough apart that "
        "seeing a gap this wide **would be surprising** if there were truly no difference. "
        "That is what “significant” means here—not “important in real life.”"
    )
else:
    st.warning(
        f"**No significant difference at p < {ALPHA} (p = {ttest.pvalue:.4f}).** "
        "These two mock groups look **more like noise around the same typical score** than "
        "like a clear, repeatable split. Try widening the gap slider or increasing sample sizes."
    )

st.plotly_chart(
    build_mobility_box_figure(within_scores, between_scores),
    use_container_width=True,
)

with st.expander("What does p < 0.05 mean here?"):
    st.markdown(
        f"""
- **p-value** is **not** “the probability the hypothesis is true.”
- It answers: *If the two groups were really the same on average, how often would random sampling
  produce a gap at least as extreme as what we see?* Here that number is **{ttest.pvalue:.4f}**.
- A small p-value means “that would be rare by chance alone,” so we **tentatively** say the averages
  look different **for this comparison, once, with these assumptions**.
"""
    )

with st.expander("Assumptions & limitations (short version)"):
    st.markdown(
        """
- **Independent scores** — in real surveys, people can be correlated (families, regions), which
  can make p-values **too optimistic**.
- **Welch’s t-test** allows unequal spread between groups; it still expects roughly bell-shaped
  distributions without extreme outliers dominating the mean.
- **This is mock data** for teaching visualization; do not cite it as Census findings.
- **One test, one banner** — repeating tests on many slices until something looks “significant”
  inflates false positives.
"""
    )

st.caption(
    f"SciPy: `scipy.stats.ttest_ind(..., equal_var=False)` (Welch). "
    f"Group sizes: {WITHIN_STATE_LABEL} n={ttest.n_within}; "
    f"{BETWEEN_STATES_LABEL} n={ttest.n_between}."
)

# Light sanity: optional normality hint for curious readers (does not gate the main banner)
with st.expander("Optional: quick normality check (Shapiro–Wilk)"):
    if ttest.n_within >= 3 and ttest.n_between >= 3:
        _sw_w, sw_pw = stats.shapiro(within_scores)
        _sw_b, sw_pb = stats.shapiro(between_scores)
        st.write(
            f"Within-state Shapiro p={float(sw_pw):.4f}; between-state Shapiro p={float(sw_pb):.4f}. "
            "Small p suggests departure from perfect normality; t-tests are often still reasonable at moderate n."
        )
    else:
        st.write("Need at least 3 points per group for this check.")
