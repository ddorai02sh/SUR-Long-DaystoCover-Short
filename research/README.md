# Research workspace

[Portfolio overview](../README.md) · [Report and presentation](../reports/README.md)

This folder contains the technical material behind the portfolio overview.

- [Strategy](docs/STRATEGY.md), [validation](docs/VALIDATION.md) and [sensitivity](docs/SENSITIVITY.md)
- [Result-review notebook](notebooks/01_research_review.ipynb) and [sensitivity notebook](notebooks/03_sensitivity_review.ipynb)
- [Execution instructions](docs/REPRODUCIBILITY.md) and [licensed-input definitions](docs/DATA.md)
- `4_code/`: shared research engine; `results/`: included aggregate snapshots
- `scripts/`: figure builders; `tests/`: saved-result checks; `assets/`: displayed figures

From the repository root:

~~~bash
cd research
python -m unittest discover -s tests -v
python review.py
~~~
