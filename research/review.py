"""Dependency-free checks and metrics for the archived, aggregate research results.

This module reviews saved results. It never creates new security selections or
claims to replace the licensed-data backtest.
"""
from __future__ import annotations

import csv
import math
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def records(path: str) -> list[dict[str, str]]:
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def nav(returns: list[float]) -> list[float]:
    values = [1.0]
    for value in returns:
        if not math.isfinite(value) or value <= -1:
            raise ValueError("Returns must be finite and greater than -100%.")
        values.append(values[-1] * (1 + value))
    return values


def performance(returns: list[float], rf: list[float], *, include_initial: bool = True) -> dict[str, float]:
    if len(returns) != len(rf) or len(returns) < 2:
        raise ValueError("Aligned returns and RF with at least two months are required.")
    values = nav(returns)
    excess = [value - rate for value, rate in zip(returns, rf)]
    if not all(math.isfinite(x) for x in excess):
        raise ValueError("Non-finite excess return.")
    volatility = statistics.stdev(excess)
    if volatility == 0:
        raise ValueError("Sharpe is undefined for constant excess returns.")
    # The archived engine starts its running peak at the first month-end NAV.
    # The portfolio review also reports the conventional initial-capital anchor.
    observed = values if include_initial else values[1:]
    peak, drawdown = observed[0], 0.0
    for value in observed:
        peak = max(peak, value)
        drawdown = min(drawdown, value / peak - 1)
    return {
        "CAGR": values[-1] ** (12 / len(returns)) - 1,
        "Sharpe": statistics.mean(excess) / volatility * math.sqrt(12),
        "Vol": statistics.stdev(returns) * math.sqrt(12),
        "MDD": drawdown,
        "ending_nav": values[-1],
    }


def drawdowns(returns: list[float]) -> list[float]:
    peak = 1.0
    output = []
    for value in nav(returns):
        peak = max(peak, value)
        output.append(value / peak - 1)
    return output


def audit() -> dict[str, object]:
    monthly = records("results/monthly_returns.csv")
    if len(monthly) != 116:
        raise AssertionError("Expected the archived 116-month sample.")
    expected = {x["method"]: x for x in records("results/weighting_comparison.csv")}
    rf = [float(x["rf_return"]) for x in monthly]
    metrics = {}
    for method in ("equal", "minvar", "final"):
        returns = [float(x[method + "_return"]) for x in monthly]
        metrics[method] = performance(returns, rf)
        archived_convention = performance(returns, rf, include_initial=False)
        for key in ("CAGR", "Sharpe", "Vol", "MDD"):
            if abs(archived_convention[key] - float(expected[method][key])) > 1e-8:
                raise AssertionError(f"Archived metrics do not reconcile: {method}/{key}")
    short_months = sum(float(x["short_exposure"]) > 0 for x in monthly)
    if short_months != 86:
        raise AssertionError("Short-active month count changed.")
    costs = records("results/monthly_costs.csv")
    if len(costs) != len(monthly):
        raise AssertionError("Cost and return samples differ.")
    max_error = 0.0
    for row, month in zip(costs, monthly):
        expected_return = (float(row["long_gross"]) + float(row["short_gross"])
                           - float(row["trading_cost"]) - float(row["borrow_cost"])
                           + float(row["rebate"]))
        max_error = max(max_error, abs(expected_return - float(month["final_return"])))
    if max_error > 1e-10:
        raise AssertionError("Return/cost decomposition failed.")
    return {"months": len(monthly), "short_months": short_months,
            "long_only_months": len(monthly) - short_months,
            "max_cost_reconciliation_error": max_error, "metrics": metrics,
            "mdd_convention": "Review includes initial NAV=1; archive starts at first month-end. Minvar MDD differs."}


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, ensure_ascii=False))
