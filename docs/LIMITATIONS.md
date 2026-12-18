# Limitations

## Retrospective selection and OOS

Multiple signals, parameter choices and weighting schemes were inspected on the same history. Later blocks that informed design revisions are not untouched OOS. The anchored charts are historical diagnostics, not proof that selection bias has been removed.

## Target returns versus capacity

Returns assume full target-weight execution. Capacity estimates use 21-day ADV × daily limit × days and do not reconstruct intraday order books, actual borrow, price impact or unfilled-order P&L. Do not combine an estimated fill fraction with target-weight returns and call the result realized performance.

## Allocation implementation

Inverse-covariance weights are clipped and renormalized rather than solved as an exact constrained QP. Industry caps relax to at least 1 / available industry count when necessary. A statement that the cap is always strictly 30% would be incorrect.

## Point-in-time data

Missing industry labels are partly filled with present-day Naver classifications or another month's records. These are not necessarily point-in-time. Forecast availability, short-balance publication lags, membership changes, trading halts and delisting exits need further verification. Last-observed-price exits do not guarantee that the shares could have been liquidated.

## Costs, borrow and exposure

Trading and borrowing costs are fixed assumptions. A CD91 rebate is not a substitute for actual broker financing terms. Stock-specific fees, recalls and forced buy-ins are incomplete. Next-close stops cannot guarantee a loss ceiling.

Dollar-neutral entry amounts do not imply beta neutrality. Prices and stops change exposures, while ban months are long-only. The whole-sample result is not a pure continuously market-neutral record.

## Metrics and documents

Monthly MDD differs from daily or intraday drawdown, and the initial-NAV anchor matters. The displayed TR benchmark is a reconstructed proxy, not the official index. Archived reports may use other benchmark and chart conventions.

The supplied final PDFs are preserved in their original language and form. Some older English-archive figures differ from the current reviewed CSVs. Read each artifact with its stated assumptions.

## Attribution and sensitivity

Matching does not equalize exact sector weight totals or beta. Control overlap and fallback matching remain. Full-sample parameter curves are not independent experiments and do not establish a future optimum. Individual-leg ablations do not add into causal shares of alpha.

## Distribution

This portfolio omits licensed security-level inputs and parts of the historical experiment pipeline. Team agreement and vendor terms determine the permitted redistribution scope; uploading a portfolio does not grant a new license.
