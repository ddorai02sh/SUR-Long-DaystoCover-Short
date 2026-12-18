# Decisions and trade-offs

| Problem | Choice | Benefit sought | Remaining trade-off |
|---|---|---|---|
| Equal-sized EPS upgrades mean different things across firms | Standardize revisions by own historical variability | Compare upgrades with a stock's normal noise | Window and FY-switch dependence |
| Absolute short interest is hard to compare | Normalize by trading turnover | Positioning relative to everyday activity | Illiquidity and squeeze risk are not separated |
| Covariance estimates are noisy and risk changes | LW correlation × EWMA volatility | Stability with recent volatility response | Estimation-window and half-life uncertainty |
| MV weights may concentrate in low-turnover names | Add square-root ADV weights | Greater estimated order capacity | Lower historical Sharpe than MV alone |
| Common industry rebounds can hurt shorts together | Industry name/weight controls | Limit a concentrated industry bet | Restricted candidates; infeasible caps relax |
| Frequent replacement creates trading costs | 2× retention bands | Holding continuity | Not always holding only the newest top-ranked names |
| Weighting might substitute for the factors | Same-weighting matched-control comparison | Separate a selection diagnostic | Not causal validation or independent OOS |

These are shared research decisions. The repository does not assign an unverified sole proposer or individual contribution percentage. A method is not justified merely because an AI tool suggested it, and an untested idea is not presented as an adopted rule.
