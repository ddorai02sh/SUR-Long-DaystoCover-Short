![SUR × DTC — From signal to execution](assets/hero.svg)

# SUR Long · Days-to-Cover Short
### From stock-selection signals to a tradable portfolio

**Portfolio edition maintained by Seohyun Jang · QUANTIFI, Sogang University · Team 3**

A Korean equity long–short research project combining earnings-forecast revisions, short-interest positioning, covariance-based allocation and trading-capacity estimates. This repository presents both the historical results and the decisions behind them.

**[Strategy Report · PDF](reports/Strategy_Report.pdf)** · **[Final Presentation · PDF](reports/Final_Presentation.pdf)**

<table>
<tr>
<td width="50%" align="center"><strong>Strategy Report</strong><br/>26 pages · Korean original<br/><br/><a href="reports/Strategy_Report.pdf"><img src="assets/strategy_report_preview.png" height="260" alt="Strategy report cover; click to open the PDF"/></a></td>
<td width="50%" align="center"><strong>Final Presentation</strong><br/>33 slides · PDF version<br/><br/><a href="reports/Final_Presentation.pdf"><img src="assets/final_presentation_preview.png" height="260" alt="Final presentation cover; click to open the PDF"/></a></td>
</tr>
</table>

<sub>Click a title or cover to open the file. The supplied final PDFs are preserved unchanged, including their original language and contact details. An <a href="reports/team_report_en.pdf">archived English report</a> is also available.</sub>

> Historical research, not live performance. Portfolio returns assume full target-weight execution after modeled costs. Capacity is a separate ADV-based estimate. Retrospective checks are not independent, untouched out-of-sample evidence.

## Research question

**Does a useful stock-selection signal remain useful after portfolio risk and trading capacity are taken seriously?**

Minimum-variance weights can concentrate capital in names with low estimated volatility but limited turnover. We therefore examined three separate decisions:

| Decision | Research approach |
|---|---|
| Which stocks? | SUR identifies unusually strong EPS forecast upgrades; DTC measures short interest relative to trading activity. |
| How much capital? | Blend covariance-based weights with square-root average daily traded-value weights. |
| Can the orders be absorbed? | Estimate order capacity by capital per leg, daily ADV limit and execution horizon. |

![Selection, allocation and execution](assets/strategy_map.svg)

## Strategy at a glance

| Component | Final v8 rules |
|---|---|
| Long universe | Common shares in the top 30% by market capitalization, subject to trading-availability conditions |
| Long signal | Top 10% by SUR: one-month EPS forecast revision divided by that stock's trailing revision volatility |
| Short universe | Historical KOSPI200 constituents; exclude overheated names and long holdings |
| Short signal | Top 10% by days-to-cover: lagged short-interest ratio divided by 21-day average turnover |
| Rebalancing | Monthly, with 2× retention bands for existing holdings |
| Risk estimate | 252-day Ledoit–Wolf correlation × EWMA volatility, 20-trading-day half-life |
| Weights | Minimum-variance-based weights mixed with √ADV21 weights; liquidity mix 0.65 long / 0.70 short |
| Industry controls | At most three short names per industry; 30% target weight cap on each leg |
| Exposure | 100% long / 100% short at entry when shorting is permitted; 100% long-only during bans |
| Stop and costs | Short +30% close trigger, cover at the next close; 25bp one-way trading cost, 3% annual borrow, CD91 proceeds rebate |

The inverse-covariance solution is clipped at zero and renormalized; it is not an exact nonnegative-constrained QP. Industry weight caps are relaxed when the candidate industry count makes the stated cap infeasible. [Formulas and implementation →](docs/STRATEGY.md)

## Results

**Holding period:** January 2017–August 2026, 116 months: 86 short-active months and 30 long-only months.

| Same signals, different weighting | CAGR | Sharpe | Annual volatility | Monthly MDD |
|---|---:|---:|---:|---:|
| Equal-weight baseline | 21.66% | 1.082 | 17.60% | −20.12% |
| Minimum-variance baseline | 23.61% | **1.476** | **13.58%** | **−11.21%** |
| **Final liquidity blend** | **26.81%** | **1.254** | 18.70% | −18.92% |

Returns include dividends and modeled costs; Sharpe deducts CD91. MDD includes initial NAV=1. The archived first-month-end convention gives −11.02% for the minimum-variance baseline; the original CSV is preserved and both definitions are checked.

![Portfolio NAV and drawdown](assets/performance.png)

The benchmark above is a **reconstructed KOSPI200 total-return proxy**, not the official TR index. Shaded periods are long-only ban months. The final blend is not the maximum-Sharpe portfolio: it trades some historical risk-adjusted performance for estimated capacity.

![Annual holding-period returns](assets/annual_returns.png)

## Signal diagnostics

![SUR and DTC quintile diagnostics](assets/signal_quintiles.png)

These are archived equal-weight stock-basket diagnostics, not the after-cost portfolio. DTC bars show the stocks' long returns, **not short P&L**, over 86 observed short-active months. Higher DTC can reflect both informative bearish positioning and squeeze risk; it is not a direct measure of investor conviction.

## Trading capacity

At **KRW 100bn per leg**, a daily limit of **10% of 21-day ADV**, and **five trading days**:

| Archived capacity study | Overall | Long orders | Short orders |
|---|---:|---:|---:|
| MV baseline | 50.7% | 49.4% | 54.7% |
| **Final blend** | **81.0%** | **81.2%** | **80.2%** |

![Capacity by capital per leg](assets/capacity.png)

These are period-wide order-value-weighted estimates, **not actual fills or a minimum achieved every month**. The final portfolio's monthly overall estimate was below 80% in about 39.7% of months. Unfilled orders, market impact and actual borrow supply are not fed back into the reported return path.

## Does weighting dilute the factors?

The archived attribution experiment replaces selected names with peers matched on industry, size and ADV, while retaining the same weighting rule.

![Factor-selection attribution](assets/attribution.png)

| Final weighting retained | Actual / median control Sharpe |
|---|---:|
| Actual SUR + DTC selections | **1.254** |
| SUR selections replaced | 0.786 |
| DTC selections replaced | 0.863 |
| Both selections replaced | 0.280 |

There are 200 trials per comparison and seven comparison types. Exact sector weights and beta are not identical. This is retrospective attribution, not causal alpha decomposition or independent OOS. Recent DTC replacement evidence is weaker: signal months from 2022 onward have HAC t≈1.43 and p≈0.153. [Validation design →](docs/VALIDATION.md)

## Sensitivity analysis

### 44 archived parameter runs

![Parameter sensitivity](assets/parameter_sensitivity.png)

Red points mark the selected v8 rules. The 44 stored rows include a repeated baseline in each of 11 parameter families. Some alternatives have higher historical Sharpe; the final design is not presented as a universal optimum. The grid covers selection fractions, signal windows, retention bands, short rebalance intervals, stops, EWMA half-life and industry constraints.

### 11 liquidity-blend pairs

![Liquidity blend sensitivity](assets/blend_sensitivity.png)

The selected pair is **0.65 long / 0.70 short**. In the archived tested grid, these are the first coefficients clearing an 80% period-wide estimate on the relevant leg. More liquidity weighting does not automatically improve Sharpe, and the threshold is not a monthly fill guarantee.

### 66 archived variants across historical blocks

![Historical anchored comparison](assets/anchored_comparison.png)

Selection on an earlier block and inspection on a later block provide a useful hindsight diagnostic. However, these blocks had already been examined during research, so this chart is **not a claim of untouched OOS performance**. [Definitions, sources and caveats →](docs/SENSITIVITY.md)

## Risk profile

![Rolling volatility](assets/rolling_risk.png)

Dollar neutrality at entry is not beta neutrality, and exposure drifts with prices and stops. Short-selling bans create directional long-only exposure.

<details>
<summary><strong>Show entry and month-end exposure diagnostics</strong></summary>

![Entry and month-end exposure](assets/exposure.png)

</details>

## Reproduce the review

### Without licensed market data

~~~bash
python -m unittest discover -s tests -v
python review.py
python -m pip install -r requirements-review.txt
python scripts/build_figures.py
python scripts/build_diagnostics.py
~~~

- [Result-review notebook](notebooks/01_research_review.ipynb)
- [Sensitivity-review notebook](notebooks/03_sensitivity_review.ipynb)

These notebooks use included aggregate results. Their execution is **not a new security-level backtest**.

### With licensed inputs

~~~bash
python -m pip install -r requirements.txt
python run_backtest.py --check-data
python run_backtest.py
~~~

Prepare the 15 files documented in [Data](docs/DATA.md). The [licensed-data notebook](notebooks/02_backtest_with_licensed_data.ipynb) explicitly skips the full run when inputs are absent. [Reproduction scope →](docs/REPRODUCIBILITY.md)

## Files and research notes

| Resource | Purpose |
|---|---|
| [Strategy report](reports/Strategy_Report.pdf) | Supplied final report, 26 pages, Korean original |
| [Final presentation](reports/Final_Presentation.pdf) | Supplied final slides, 33 pages, original PDF |
| [English report archive](reports/team_report_en.pdf) | Earlier English translation; some archived figures and conventions differ |
| [Research brief](reports/research_brief.pdf) | Four-page summary of the reviewed aggregate results |
| [Strategy](docs/STRATEGY.md) | Signals, weighting, costs and implementation |
| [Sensitivity](docs/SENSITIVITY.md) | Archived grids, selected rules and limits of inference |
| [Validation](docs/VALIDATION.md) | Matched controls, capacity estimates and weaker recent evidence |
| [Decisions](docs/DECISIONS.md) | Alternatives, trade-offs and unresolved questions |
| [Limitations](docs/LIMITATIONS.md) | Data timing, execution, borrow and selection risks |
| [Source notes](docs/SOURCE_NOTES.md) | Original artifacts versus new portfolio presentation |

## Team and contribution

**Joint research:** Jiyeon Ryu · Jongwon Chae · Jaesang Lee · **Seohyun Jang** · Taeeun Kwon — QUANTIFI Team 3.

Strategy design, experiments, validation, interpretation and report writing were largely carried out together. This is a personal portfolio edition of that shared work, **not a claim of sole authorship**. No arbitrary individual contribution percentage is assigned.

**Seohyun Jang** maintains this edition. The repository preserves the shared engine and adds an English research narrative, original visualizations, review notebooks and artifact checks. AI tools assisted with presentation and tooling. New commits are not presented as a reconstruction of the team's historical collaboration.

A [team member's public archive](https://github.com/ryujiyeon02/QUANTIFI-SUR-DTC-longshort) presents the same joint research separately. The narrative and charts here were prepared from the supplied local project artifacts rather than copied from that repository.

## Repository structure

~~~text
├── README.md
├── review.py                    # Dependency-free aggregate-result audit
├── run_backtest.py              # Original engine entry point
├── 4_code/                     # Preserved research engine and data converter
├── assets/                     # Report covers and result/sensitivity figures
├── notebooks/                  # Review, licensed backtest, sensitivity
├── docs/                       # English methods, validation and caveats
├── reports/                    # Supplied final PDFs and supporting reports
├── results/                    # Aggregate snapshots and archived controls
├── scripts/                    # Rebuild result and sensitivity visualizations
└── tests/                      # Arithmetic, schema and artifact checks
~~~

**Tools:** Python · NumPy · pandas · scikit-learn · statsmodels · Matplotlib · Jupyter.

Licensed security-level DataGuide data are not distributed. Original PDFs and legacy source artifacts retain their source language; reader-facing documentation, notebooks and new chart labels are in English. No redistribution license is granted without the joint rights holders' agreement. Research only, not investment advice.
