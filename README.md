# Analyze US Census Data — Mobility t-test demo

Small **Streamlit** app that walks through a **two-sample t-test** (Welch) on **synthetic** “mobility scores” for two groups: **relocated within state** vs **relocated between states**. It is a teaching UI (not Census microdata).

## Features

- Live **t-statistic** and **p-value** via SciPy (`ttest_ind`, unequal variances).
- Plain-language **significant / not significant** banner at **α = 0.05**.
- **Plotly** side-by-side box plots.
- Reproducible mock data: seed, sample sizes, and mean gap sliders.

## Requirements

- Python **3.10+**

## Quick start

```bash
cd analyze-us-census-data
python -m pip install -e .
python -m streamlit run app.py
```

Prefer `python -m streamlit` so you do not rely on the `streamlit` script being on `PATH`. On older PowerShell, chain commands with `;` instead of `&&`.

## Development

```powershell
python -m pip install -e ".[dev]"
python -m pytest
```

## Layout

| Path | Role |
|------|------|
| `app.py` | Streamlit entry |
| `src/mobility_dashboard/` | Mock data, stats wrapper, Plotly figure builder |
| `tests/` | Pytest suite |

## License

Add a `LICENSE` file if you publish this repository publicly.
