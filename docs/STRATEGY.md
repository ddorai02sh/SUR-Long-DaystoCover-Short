# From signal to portfolio

## 1. Stock-selection signals

### Long: unusually strong earnings-forecast upgrades

~~~text
SUR(i,t) = one-month EPS forecast revision(i,t)
           / trailing 12-month standard deviation of that stock's revisions
~~~

The numerator is a change in analyst forecasts, not realized earnings. The denominator is the stock's own revision history, not cross-sectional dispersion. SUR does not subtract the historical mean, so it is not a conventional time-series z-score.

- Common shares in the top 30% by market cap, subject to trading-availability checks.
- Monthly cross-sectional 1%/99% winsorization: clip to boundary values, do not delete observations.
- At least eight observations in the trailing 12 months; the current month is included.
- FY1 in January–October, FY2 in November–December. This fixed switch does not equalize forecast maturity.
- Top 10% selection; 2× retention band for existing holdings.

### Short: short interest relative to trading activity

~~~text
DTC ranking signal = short-interest ratio lagged by three trading days
                     / 21-day average trading turnover
~~~

Turnover is approximated with traded value divided by market capitalization; source units must be consistent. The engine ranks the resulting signal. High DTC can indicate liquidation burden and accumulated positioning, but does not directly reveal conviction and can also imply squeeze risk.

- Historical KOSPI200 constituents; KOSDAQ150 membership is not a filter.
- Exclude overheated stocks and names already selected for the long leg.
- Top 10%, 2× retention band, at most three short names per industry.

## 2. Capital allocation

~~~text
Sigma(i,j) = LW correlation(i,j) × EWMA volatility(i) × EWMA volatility(j)
raw solution = inverse(Sigma) × ones
MV-based weights = clip negative entries to zero, then normalize

liquidity weight(i) = sqrt(ADV21(i)) / sum_j sqrt(ADV21(j))
final weights = (1-a) × MV-based weights + a × liquidity weights
~~~

Correlation uses 252 trading days. Volatility uses exponential weighting with a 20-trading-day half-life. The liquidity coefficient is 0.65 for long and 0.70 for short. Industry weights are redistributed toward a 30% cap on each leg.

Implementation caveats:

1. Clipping and renormalizing the inverse-covariance solution is not the exact solution to a nonnegative-constrained minimum-variance QP.
2. The engine relaxes the industry cap to max(configured cap, 1 / available industry count) when the requested constraint is infeasible.

## 3. Execution and P&L assumptions

- Month-end signal; enter/exit at the next trading day's close.
- Enter 100% long / 100% short when shorting is permitted.
- Long-only at 100% during short-selling bans.
- A short that closes at least 30% above entry triggers covering at the next close. This does not cap realized loss at 30%.
- Trading cost: 25bp one way. Borrow: 3% annually. Short proceeds earn modeled CD91.
- Holding-period returns include dividends via adjusted total-return prices.

The return engine assumes full target-weight execution. ADV-based capacity is a separate diagnostic; unfilled orders and delayed fills are not incorporated into the NAV path.

## 4. Why the final blend?

The minimum-variance baseline has higher historical Sharpe than the final blend. The final design is a return–risk–capacity compromise, not a universal maximum-Sharpe solution. Its generalization requires frozen rules, genuinely unseen observations and realistic execution/borrow validation.
