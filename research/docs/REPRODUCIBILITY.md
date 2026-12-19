# Reproduction paths

Run the commands below from the `research/` directory: `cd research` from the repository root. Start Jupyter from this directory or open a notebook in `research/notebooks/`.

## A. Review aggregate results without licensed inputs

Included CSVs contain fund-level monthly returns, costs, capacity estimates, controls and sensitivity summaries. They do not contain the licensed security-level price, EPS or short-interest panels.

~~~bash
python -m unittest discover -s tests -v
python review.py
python -m pip install -r requirements-review.txt
python scripts/build_figures.py
python scripts/build_diagnostics.py
~~~

- 01_research_review.ipynb: saved-return, cost, capacity and attribution review.
- 03_sensitivity_review.ipynb: saved parameter grids, blends and historical blocks.

These notebooks compute summaries from included snapshots. Executing them is not a fresh security-level simulation.

## B. Run the shared engine with licensed data

~~~bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python run_backtest.py --check-data
python run_backtest.py
~~~

Place all 15 required inputs under 3_processed_data/. See [Data](DATA.md) for units, schema and file names. New outputs go to results/local_run/ without overwriting the archived review results.

02_backtest_with_licensed_data.ipynb exposes the same path and explicitly skips the run if inputs are missing. The existence check does not validate schemas or point-in-time accuracy.

## Environment and scope

- Preparation uses Python 3.12; the artifact tests require only the standard library.
- Full-engine dependencies are in requirements.txt; review/plotting dependencies are in requirements-review.txt.
- These are not a complete lockfile of the original research environment.
- The two shared engine/data-conversion files are preserved unchanged. Helpers, English documentation and plots are portfolio tooling.
- Legacy source comments, original PDF language and archived source labels are preserved for provenance. New reader-facing text is English.
- This repository update reruns review notebooks and artifact checks, not the underlying strategy, sensitivity simulations or matched-control trials.
- Passing tests is not evidence of future profitability or independent OOS.
