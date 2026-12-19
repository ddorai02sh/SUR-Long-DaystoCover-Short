![SUR × DTC — From signal to execution](research/assets/hero.svg)

# SUR Long · Days-to-Cover Short
### From stock-selection signals to a tradable portfolio

**Portfolio edition maintained by Seohyun Jang · QUANTIFI, Sogang University**

A Korean equity long–short research project combining earnings-forecast revisions, short-interest positioning, covariance-based allocation and trading-capacity estimates. This repository presents both the historical results and the decisions behind them.

<br>

**[Strategy Report · PDF](reports/Strategy_Report.pdf)** · **[Final Presentation · PDF](reports/Final_Presentation.pdf)**

<br>

<table>
<tr>
<td width="50%" align="center" valign="middle"><strong>Strategy Report</strong><br/>26 pages · Korean original<br/><br/><a href="reports/Strategy_Report.pdf"><img src="research/assets/strategy_report_preview.png" height="260" alt="Strategy report cover; click to open the PDF"/></a></td>
<td width="50%" align="center" valign="middle"><strong>Final Presentation</strong><br/>33 slides · PDF version<br/><br/><a href="reports/Final_Presentation.pdf"><img src="research/assets/final_presentation_preview.png" height="260" alt="Final presentation cover; click to open the PDF"/></a></td>
</tr>
</table>

> Historical research, not live performance. Portfolio returns assume full target-weight execution after modeled costs. Capacity is a separate ADV-based estimate. Retrospective checks are not independent, untouched out-of-sample evidence.

## Research question

**Does a useful stock-selection signal remain useful after portfolio risk and trading capacity are taken seriously?**

Minimum-variance weights can concentrate capital in names with low estimated volatility but limited turnover. We therefore examined three separate decisions:

<br>

<table>
<thead>
<tr><th align="center" valign="middle"><sub>Decision</sub></th><th align="center" valign="middle"><sub>Research approach</sub></th></tr>
</thead>
<tbody>
<tr><td align="center" valign="middle"><sub>Which stocks?</sub></td><td align="center" valign="middle"><sub>SUR identifies unusually strong EPS forecast upgrades; DTC measures short interest relative to trading activity.</sub></td></tr>
<tr><td align="center" valign="middle"><sub>How much capital?</sub></td><td align="center" valign="middle"><sub>Blend covariance-based weights with square-root average daily traded-value weights.</sub></td></tr>
<tr><td align="center" valign="middle"><sub>Can the orders be absorbed?</sub></td><td align="center" valign="middle"><sub>Estimate order capacity by capital per leg, daily ADV limit and execution horizon.</sub></td></tr>
</tbody>
</table>

![Selection, allocation and execution](research/assets/strategy_map.svg)

## Strategy at a glance

<table>
<thead>
<tr><th align="center" valign="middle"><sub>Component</sub></th><th align="center" valign="middle"><sub>Final v8 rules</sub></th></tr>
</thead>
<tbody>
<tr><td align="center" valign="middle"><sub>Long universe</sub></td><td align="center" valign="middle"><sub>Common shares in the top 30% by market capitalization, subject to trading-availability conditions</sub></td></tr>
<tr><td align="center" valign="middle"><sub>Long signal</sub></td><td align="center" valign="middle"><sub>Top 10% by SUR: one-month EPS forecast revision divided by that stock's trailing revision volatility</sub></td></tr>
<tr><td align="center" valign="middle"><sub>Short universe</sub></td><td align="center" valign="middle"><sub>Historical KOSPI200 constituents; exclude overheated names and long holdings</sub></td></tr>
<tr><td align="center" valign="middle"><sub>Short signal</sub></td><td align="center" valign="middle"><sub>Top 10% by days-to-cover: lagged short-interest ratio divided by 21-day average turnover</sub></td></tr>
<tr><td align="center" valign="middle"><sub>Rebalancing</sub></td><td align="center" valign="middle"><sub>Monthly, with 2× retention bands for existing holdings</sub></td></tr>
<tr><td align="center" valign="middle"><sub>Risk estimate</sub></td><td align="center" valign="middle"><sub>252-day Ledoit–Wolf correlation × EWMA volatility, 20-trading-day half-life</sub></td></tr>
<tr><td align="center" valign="middle"><sub>Weights</sub></td><td align="center" valign="middle"><sub>Minimum-variance-based weights mixed with √ADV21 weights; liquidity mix 0.65 long / 0.70 short</sub></td></tr>
<tr><td align="center" valign="middle"><sub>Industry controls</sub></td><td align="center" valign="middle"><sub>At most three short names per industry; 30% target weight cap on each leg</sub></td></tr>
<tr><td align="center" valign="middle"><sub>Exposure</sub></td><td align="center" valign="middle"><sub>100% long / 100% short at entry when shorting is permitted; 100% long-only during bans</sub></td></tr>
<tr><td align="center" valign="middle"><sub>Stop and costs</sub></td><td align="center" valign="middle"><sub>Short +30% close trigger, cover at the next close; 25bp one-way trading cost, 3% annual borrow, CD91 proceeds rebate</sub></td></tr>
</tbody>
</table>

The inverse-covariance solution is clipped at zero and renormalized; it is not an exact nonnegative-constrained QP. Industry weight caps are relaxed when the candidate industry count makes the stated cap infeasible. [Formulas and implementation →](research/docs/STRATEGY.md)

## Results

**Holding period:** January 2017–August 2026, 116 months: 86 short-active months and 30 long-only months.

<br>

<table>
<thead>
<tr><th align="center" valign="middle"><sub>Same signals, different weighting</sub></th><th align="center" valign="middle"><sub>CAGR</sub></th><th align="center" valign="middle"><sub>Sharpe</sub></th><th align="center" valign="middle"><sub>Annual volatility</sub></th><th align="center" valign="middle"><sub>Monthly MDD</sub></th></tr>
</thead>
<tbody>
<tr><td align="center" valign="middle"><sub>Equal-weight baseline</sub></td><td align="center" valign="middle"><sub>21.66%</sub></td><td align="center" valign="middle"><sub>1.082</sub></td><td align="center" valign="middle"><sub>17.60%</sub></td><td align="center" valign="middle"><sub>−20.12%</sub></td></tr>
<tr><td align="center" valign="middle"><sub>Minimum-variance baseline</sub></td><td align="center" valign="middle"><sub>23.61%</sub></td><td align="center" valign="middle"><sub><strong>1.476</strong></sub></td><td align="center" valign="middle"><sub><strong>13.58%</strong></sub></td><td align="center" valign="middle"><sub><strong>−11.21%</strong></sub></td></tr>
<tr><td align="center" valign="middle"><sub><strong>Final liquidity blend</strong></sub></td><td align="center" valign="middle"><sub><strong>26.81%</strong></sub></td><td align="center" valign="middle"><sub><strong>1.254</strong></sub></td><td align="center" valign="middle"><sub>18.70%</sub></td><td align="center" valign="middle"><sub>−18.92%</sub></td></tr>
</tbody>
</table>

Returns include dividends and modeled costs; Sharpe deducts CD91. MDD includes initial NAV=1. The archived first-month-end convention gives −11.02% for the minimum-variance baseline; the original CSV is preserved and both definitions are checked.

<br>

![Portfolio NAV and drawdown](research/assets/performance.png)

The benchmark above is a **reconstructed KOSPI200 total-return proxy**, not the official TR index. Shaded periods are long-only ban months. The final blend is not the maximum-Sharpe portfolio: it trades some historical risk-adjusted performance for estimated capacity.

<br>

![Annual holding-period returns](research/assets/annual_returns.png)

## Signal diagnostics

![SUR and DTC quintile diagnostics](research/assets/signal_quintiles.png)

These are archived equal-weight stock-basket diagnostics, not the after-cost portfolio. DTC bars show the stocks' long returns, **not short P&L**, over 86 observed short-active months. Higher DTC can reflect both informative bearish positioning and squeeze risk; it is not a direct measure of investor conviction.

<br>

## Trading capacity

At **KRW 100bn per leg**, a daily limit of **10% of 21-day ADV**, and **five trading days**:

<br>

<table>
<thead>
<tr><th align="center" valign="middle"><sub>Archived capacity study</sub></th><th align="center" valign="middle"><sub>Overall</sub></th><th align="center" valign="middle"><sub>Long orders</sub></th><th align="center" valign="middle"><sub>Short orders</sub></th></tr>
</thead>
<tbody>
<tr><td align="center" valign="middle"><sub>MV baseline</sub></td><td align="center" valign="middle"><sub>50.7%</sub></td><td align="center" valign="middle"><sub>49.4%</sub></td><td align="center" valign="middle"><sub>54.7%</sub></td></tr>
<tr><td align="center" valign="middle"><sub><strong>Final blend</strong></sub></td><td align="center" valign="middle"><sub><strong>81.0%</strong></sub></td><td align="center" valign="middle"><sub><strong>81.2%</strong></sub></td><td align="center" valign="middle"><sub><strong>80.2%</strong></sub></td></tr>
</tbody>
</table>

![Capacity by capital per leg](research/assets/capacity.png)

These are period-wide order-value-weighted estimates, **not actual fills or a minimum achieved every month**. The final portfolio's monthly overall estimate was below 80% in about 39.7% of months. Unfilled orders, market impact and actual borrow supply are not fed back into the reported return path.

<br>

## Does weighting dilute the factors?

The archived attribution experiment replaces selected names with peers matched on industry, size and ADV, while retaining the same weighting rule.

<br>

![Factor-selection attribution](research/assets/attribution.png)

<table>
<thead>
<tr><th align="center" valign="middle"><sub>Final weighting retained</sub></th><th align="center" valign="middle"><sub>Actual / median control Sharpe</sub></th></tr>
</thead>
<tbody>
<tr><td align="center" valign="middle"><sub>Actual SUR + DTC selections</sub></td><td align="center" valign="middle"><sub><strong>1.254</strong></sub></td></tr>
<tr><td align="center" valign="middle"><sub>SUR selections replaced</sub></td><td align="center" valign="middle"><sub>0.786</sub></td></tr>
<tr><td align="center" valign="middle"><sub>DTC selections replaced</sub></td><td align="center" valign="middle"><sub>0.863</sub></td></tr>
<tr><td align="center" valign="middle"><sub>Both selections replaced</sub></td><td align="center" valign="middle"><sub>0.280</sub></td></tr>
</tbody>
</table>

There are 200 trials per comparison and seven comparison types. Exact sector weights and beta are not identical. This is retrospective attribution, not causal alpha decomposition or independent OOS. Recent DTC replacement evidence is weaker: signal months from 2022 onward have HAC t≈1.43 and p≈0.153. [Validation design →](research/docs/VALIDATION.md)

<br>

## Sensitivity analysis

### 44 archived parameter runs

![Parameter sensitivity](research/assets/parameter_sensitivity.png)

Red points mark the selected v8 rules. The 44 stored rows include a repeated baseline in each of 11 parameter families. Some alternatives have higher historical Sharpe; the final design is not presented as a universal optimum. The grid covers selection fractions, signal windows, retention bands, short rebalance intervals, stops, EWMA half-life and industry constraints.

<br>

### 11 liquidity-blend pairs

![Liquidity blend sensitivity](research/assets/blend_sensitivity.png)

The selected pair is **0.65 long / 0.70 short**. In the archived tested grid, these are the first coefficients clearing an 80% period-wide estimate on the relevant leg. More liquidity weighting does not automatically improve Sharpe, and the threshold is not a monthly fill guarantee.

<br>

### 66 archived variants across historical blocks

![Historical anchored comparison](research/assets/anchored_comparison.png)

Selection on an earlier block and inspection on a later block provide a useful hindsight diagnostic. However, these blocks had already been examined during research, so this chart is **not a claim of untouched OOS performance**. [Definitions, sources and caveats →](research/docs/SENSITIVITY.md)

<br>

## Risk profile

![Rolling volatility](research/assets/rolling_risk.png)

Dollar neutrality at entry is not beta neutrality, and exposure drifts with prices and stops. Short-selling bans create directional long-only exposure.

<br>

<details>
<summary><strong>Show entry and month-end exposure diagnostics</strong></summary>

![Entry and month-end exposure](research/assets/exposure.png)

</details>

## Reproduce the review

### Without licensed market data

~~~bash
cd research
python -m unittest discover -s tests -v
python review.py
python -m pip install -r requirements-review.txt
python scripts/build_figures.py
python scripts/build_diagnostics.py
~~~

- [Result-review notebook](research/notebooks/01_research_review.ipynb)
- [Sensitivity-review notebook](research/notebooks/03_sensitivity_review.ipynb)

These notebooks use included aggregate results. Their execution is **not a new security-level backtest**.

<br>

### With licensed inputs

~~~bash
cd research
python -m pip install -r requirements.txt
python run_backtest.py --check-data
python run_backtest.py
~~~

Prepare the 15 files documented in [Data](research/docs/DATA.md). The [licensed-data notebook](research/notebooks/02_backtest_with_licensed_data.ipynb) explicitly skips the full run when inputs are absent. [Reproduction scope →](research/docs/REPRODUCIBILITY.md)

<br>

## Files and research notes

<table>
<thead>
<tr><th align="center" valign="middle"><sub>Resource</sub></th><th align="center" valign="middle"><sub>Purpose</sub></th></tr>
</thead>
<tbody>
<tr><td align="center" valign="middle"><sub><a href="reports/Strategy_Report.pdf">Strategy report</a></sub></td><td align="center" valign="middle"><sub>Supplied final report, 26 pages, Korean original</sub></td></tr>
<tr><td align="center" valign="middle"><sub><a href="reports/Final_Presentation.pdf">Final presentation</a></sub></td><td align="center" valign="middle"><sub>Supplied final slides, 33 pages, original PDF</sub></td></tr>
<tr><td align="center" valign="middle"><sub><a href="reports/research_brief.pdf">Research brief</a></sub></td><td align="center" valign="middle"><sub>Four-page summary of the reviewed aggregate results</sub></td></tr>
<tr><td align="center" valign="middle"><sub><a href="research/docs/STRATEGY.md">Strategy</a></sub></td><td align="center" valign="middle"><sub>Signals, weighting, costs and implementation</sub></td></tr>
<tr><td align="center" valign="middle"><sub><a href="research/docs/SENSITIVITY.md">Sensitivity</a></sub></td><td align="center" valign="middle"><sub>Archived grids, selected rules and limits of inference</sub></td></tr>
<tr><td align="center" valign="middle"><sub><a href="research/docs/VALIDATION.md">Validation</a></sub></td><td align="center" valign="middle"><sub>Matched controls, capacity estimates and weaker recent evidence</sub></td></tr>
<tr><td align="center" valign="middle"><sub><a href="research/docs/DECISIONS.md">Decisions</a></sub></td><td align="center" valign="middle"><sub>Alternatives, trade-offs and unresolved questions</sub></td></tr>
<tr><td align="center" valign="middle"><sub><a href="research/docs/LIMITATIONS.md">Limitations</a></sub></td><td align="center" valign="middle"><sub>Data timing, execution, borrow and selection risks</sub></td></tr>
<tr><td align="center" valign="middle"><sub><a href="research/docs/SOURCE_NOTES.md">Source notes</a></sub></td><td align="center" valign="middle"><sub>Original artifacts versus new portfolio presentation</sub></td></tr>
</tbody>
</table>

## Team and contribution

**Joint research:** Jiyeon Ryu · Jongwon Chae · Jaesang Lee · **Seohyun Jang** · Taeeun Kwon — QUANTIFI.

Strategy design, experiments, validation, interpretation and report writing were largely carried out together. This is a personal portfolio edition of that shared work, **not a claim of sole authorship**. No arbitrary individual contribution percentage is assigned.

**Seohyun Jang** maintains this edition. The repository preserves the shared engine and adds an English research narrative, original visualizations, review notebooks and artifact checks. AI tools assisted with presentation and tooling. New commits are not presented as a reconstruction of the team's historical collaboration.

<br>

A [team member's public archive](https://github.com/ryujiyeon02/QUANTIFI-SUR-DTC-longshort) presents the same joint research separately. The narrative and charts here were prepared from the supplied local project artifacts rather than copied from that repository.

<br>

## Repository structure

~~~text
├── README.md       # Research overview, figures and report links
├── reports/        # Final report, presentation and supporting brief
└── research/       # Code, notebooks, data summaries and documentation
    ├── 4_code/
    ├── assets/
    ├── docs/
    ├── notebooks/
    ├── results/
    ├── scripts/
    ├── tests/
    ├── review.py
    ├── run_backtest.py
    └── requirements*.txt
~~~

**Tools:** Python · NumPy · pandas · scikit-learn · statsmodels · Matplotlib · Jupyter.

Licensed security-level DataGuide data are not distributed. Original PDFs and legacy source artifacts retain their source language; reader-facing documentation, notebooks and new chart labels are in English. No redistribution license is granted without the joint rights holders' agreement. Research only, not investment advice.
