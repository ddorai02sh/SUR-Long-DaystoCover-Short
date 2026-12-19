# Validation: separate the questions

| Question | Evidence included | Not established by that evidence |
|---|---|---|
| Are the signals informative? | Quintile diagnostics and matched controls | Independent future performance |
| Does weighting matter? | Equal, MV and liquidity-blend comparisons | Future superiority of one algorithm |
| Can the orders be absorbed? | ADV-based 3/5-day capacity estimates | Actual fills, borrow or execution P&L |
| Do saved numbers reconcile? | CSV audits and automated tests | Correct point-in-time source data |

## Weighting comparison

The final blend has CAGR 26.81%, Sharpe 1.254, annual volatility 18.70% and monthly MDD −18.92%. Minimum variance has higher Sharpe, 1.476. The final design did not improve every dimension.

MDD conventions differ. The legacy summary starts its running peak at the first observed month-end NAV. The review also includes initial NAV=1. Minimum-variance MDD is −11.02% under the legacy convention and −11.21% with initial capital; final-blend MDD is unchanged. Original CSVs remain unmodified.

## Does weighting erase selection information?

The archived experiment replaces actual selections with peers matched on industry, size and ADV while retaining the weighting algorithm. There are 200 trials per comparison and seven comparison types, totaling 1,400 control results.

| Final weighting retained | Actual / median control Sharpe |
|---|---:|
| Actual SUR and DTC | 1.254 |
| Replace SUR only | 0.786 |
| Replace DTC only | 0.863 |
| Replace both | 0.280 |

The actual portfolio minus the mean two-leg control has an annualized arithmetic return difference of approximately +19.23 percentage points, paired HAC(3) t≈4.26. This is **not a CAGR difference or KOSPI200-relative alpha**. The additional FF3 annualized intercept difference is about 15.00 percentage points (t≈4.75, 115 months), again relative to controls.

### Interpretation limits

- Matching does not exactly equalize sector weight totals or market beta.
- Some overlap and industry-matching relaxation remain. In the two-leg experiment, relaxations occur in 381 of 1,160,000 slots; overlap with actual selections is about 16.4%.
- Beating all 200 controls is not a model-free p-value or proof against overfitting.
- One-leg differences cannot be added into percentage shares of causal alpha.
- Recent signal months from 2022 onward provide weaker DTC replacement evidence: HAC t≈1.43, two-sided p≈0.153.
- This is retrospective attribution, not independent OOS.

## Five-day capacity

Archived assumptions: KRW 100bn per leg, 10% of 21-day ADV per day, five trading days.

| Method | Overall | Long | Short | Months with overall estimate below 80% |
|---|---:|---:|---:|---:|
| MV baseline | 50.7% | 49.4% | 54.7% | 100.0% |
| Final blend | 81.0% | 81.2% | 80.2% | 39.7% |

The first three percentages are period-wide order-value-weighted estimates. They are not monthly minimums or actual fill records. Borrow availability, endogenous impact, price changes during execution and unfilled-order P&L require separate modeling.

## Sensitivity and historical blocks

The included 44-setting grid, 11 blend pairs and 66-variant anchored comparison are archived research outputs. Figures are regenerated from those snapshots; the underlying experiments are not rerun during repository preparation. See [Sensitivity](SENSITIVITY.md).

## Reproduction is not OOS

Passing artifact tests establishes arithmetic consistency, not independent future validity. A previously inspected later period is not untouched OOS simply because it is labeled as a later block. The next step is a genuinely unseen period with rules frozen in advance.
