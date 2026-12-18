# Sensitivity analysis: what was actually tested?

The figures use previously supplied local v8 results. This update normalizes labels and redraws charts; it does not rerun the underlying strategy variants. Source hashes are in results/diagnostic_provenance.json.

## 1. One parameter family at a time

There are **44 archived rows across 11 families**. Each family repeats its baseline, so this is not 44 distinct alternative strategies or 44 independent experiments.

| Family | Tested values | Selected baseline |
|---|---|---|
| Long selection fraction | 8%, 10%, 12% | 10% |
| Short selection fraction | 8%, 10%, 12%, 15% | 10% |
| Short names per industry | 2, 3, 4, uncapped | 3 |
| Long signal | SUR 12m, 18m, 24m, raw revision | SUR 12m |
| Long retention band | 1.5×, 2×, 2.5× | 2× |
| Short retention band | 1.5×, 2×, 3× | 2× |
| Short rebalance interval | 1, 2, 3 months | 1 month |
| Short stop | None, 20%, 30%, 40% | 30% |
| EWMA half-life | 10, 20, 40, 60 trading days | 20 |
| Short industry weight cap | None, 20%, 25%, 30%, 35%, 40% | 30% |
| Long industry weight cap | None, 20%, 25%, 30%, 35%, 40% | 30% |

The signal-definition family changes more than a bare window length: the legacy 18/24-month variants also change minimum observation requirements to max(8, window/2), while raw revision omits the SUR standardization and uses the legacy raw-revision path. Industry caps retain the engine's feasibility relaxation.

### Reading the results

- Red marks selected rules, not the maximum of every curve.
- Two short names per industry has higher archived Sharpe than three (about 1.357 versus 1.254). This does not establish better future implementation.
- The two-month short rebalance run is higher than the monthly run in this table; phase/start-month sensitivity and execution still matter.
- EWMA half-life changes are less dramatic in this particular tested grid.
- The test is full-sample retrospective sensitivity, not an unbiased estimate of future parameter stability.

## 2. Liquidity mix: 11 coefficient pairs

The stored grid varies one leg while holding the other fixed:

- Long coefficient: 0, 0.45, 0.55, 0.65, 0.75, 0.85; short fixed at 0.70.
- Short coefficient: 0, 0.50, 0.60, 0.70, 0.80, 0.90; long fixed at 0.65.
- The common selected pair (0.65, 0.70) appears once, giving 11 distinct pairs.

Capacity assumptions are KRW 100bn per leg, 10% of 21-day ADV and five trading days. In this grid, 0.65 long and 0.70 short are the first tested points exceeding an 80% period-wide estimate on each relevant leg. It is not a continuous optimization proof or a monthly minimum guarantee.

The chart deliberately shows both portfolio Sharpe and relevant-leg capacity. Historical Sharpe can fall while estimated capacity rises; these objectives are not interchangeable.

## 3. Historical anchored comparison: 66 variants

| Signal-month block | Dates |
|---|---|
| S1 | December 2016–January 2020 |
| S2 | February 2020–April 2023 |
| S3 | May 2023–July 2026 |

Variants are ranked by later-block Sharpe, with earlier-block winners identified. The table preserves the archived averages over two start settings; monthly v8 is not dependent on the two-month replacement parity in the same way as older variants.

The final v8 row has S2 Sharpe about 1.414 and S3 Sharpe about 1.367. These later blocks had already been inspected during the broader research process. Therefore this is a **historical anchored comparison, not untouched OOS**.

Generic Cxx identifiers preserve the source table's row order. The v5/v6/v7/v8 reference rows have descriptive English labels; generic IDs do not imply newly invented strategy definitions.

## 4. Other diagnostics

- Signal quintiles are equal-weight stock-basket returns before portfolio-level trading and borrow costs. DTC values are stock long returns, not short P&L.
- DTC quintiles concatenate the 86 short-active observed months for geometric annualization, not a continuously investable full-period NAV.
- Annual charts group the included monthly returns by holding year; 2026 contains January–August only.
- Rolling volatility uses 12 calendar observations with at least nine valid returns. Short-basket observations are missing during bans.

These figures help explain the historical trade-offs. They are not new evidence against overfitting, and no parameter was changed in the shared engine during this repository update.
