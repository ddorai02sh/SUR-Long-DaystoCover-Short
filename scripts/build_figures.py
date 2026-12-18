"""Regenerate the portfolio's figures from the included aggregate result snapshots.

This is a visualization/review step, NOT a new security-level backtest.
"""
from __future__ import annotations

from datetime import datetime
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import review

BURGUNDY = "#982B35"
INK = "#202A38"
MUTED = "#697384"
BLUE = "#587991"
TEAL = "#477D78"
GRAY = "#9CA5AF"
GRID = "#E8EBEF"
ASSETS = ROOT / "assets"


def setup():
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.spines.left": False, "axes.spines.bottom": False,
        "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED,
        "text.color": INK, "axes.titleweight": "bold", "svg.fonttype": "none",
        "figure.facecolor": "white", "axes.facecolor": "white"})
    ASSETS.mkdir(exist_ok=True)


def save(fig, name):
    fig.savefig(ASSETS / (name + ".svg"), bbox_inches="tight",
                metadata={"Date": None, "Creator": "QUANTIFI team research / portfolio edition"})
    fig.savefig(ASSETS / (name + ".png"), dpi=150, bbox_inches="tight")
    plt.close(fig)


def style(ax):
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, pad=8)


def performance_figure():
    rows = review.records("results/monthly_returns.csv")
    dates = [datetime.fromisoformat("2017-01-02")] + [datetime.fromisoformat(r["settlement_date"]) for r in rows]
    fig, (ax, dd) = plt.subplots(2, 1, figsize=(12, 7.2), sharex=True,
                                gridspec_kw={"height_ratios": [2.3, 1], "hspace": 0.14})
    series = [("final_return", "Final liquidity blend", BURGUNDY, 2.8),
              ("minvar_return", "Min-variance baseline", TEAL, 1.6),
              ("equal_return", "Equal-weight baseline", GRAY, 1.5),
              ("kospi200_tr_proxy_return", "Reconstructed K200 TR proxy", BLUE, 1.7)]
    for key, label, color, width in series:
        returns = [float(row[key]) for row in rows]
        ax.plot(dates, review.nav(returns), label=label, color=color, lw=width)
    ax.set_yscale("log")
    ax.set_yticks([1, 2, 4, 8, 12], labels=["1x", "2x", "4x", "8x", "12x"])
    ax.set_ylim(0.65, 12.5)
    ax.set_title("Return is only half the story", loc="left", fontsize=18, pad=35)
    ax.text(0, 1.035, "Growth of 1 KRW  |  Monthly observations  |  Jan 2017 - Aug 2026", transform=ax.transAxes, color=MUTED, fontsize=10)
    ax.legend(loc="upper left", frameon=False, ncol=2, fontsize=9)
    for key, color, label in [("final_return", BURGUNDY, "Final blend"), ("kospi200_tr_proxy_return", BLUE, "TR proxy")]:
        values = [100 * x for x in review.drawdowns([float(row[key]) for row in rows])]
        dd.plot(dates, values, color=color, lw=1.5, label=label)
        if key == "final_return": dd.fill_between(dates, values, 0, color=BURGUNDY, alpha=0.08)
    for k, row in enumerate(rows):
        if float(row["short_exposure"]) == 0:
            for area in (ax, dd): area.axvspan(dates[k], dates[k + 1], color="#E4E7EB", alpha=0.45, lw=0)
    dd.set_ylabel("Drawdown (%)")
    dd.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:.0f}%"))
    dd.xaxis.set_major_locator(mdates.YearLocator())
    dd.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    for area in (ax, dd): style(area)
    fig.text(0.125, 0.015, "Shading: long-only ban months. Target-weight full execution; after modeled costs.\nTR benchmark is a reconstructed proxy, not the official KOSPI200 TR index.", fontsize=9, color=MUTED)
    fig.subplots_adjust(bottom=0.13, top=0.86)
    save(fig, "performance")


def capacity_figure():
    rows = review.records("results/capacity_estimates.csv")
    fig, (ax, bars) = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"width_ratios": [1.65, 1]})
    for method, color, label in [("minvar", GRAY, "Archived min-variance baseline"), ("final", BURGUNDY, "Archived final blend")]:
        data = sorted([r for r in rows if r["method"] == method and r["days"] == "5"], key=lambda r: float(r["aum_krw_bn"]))
        ax.plot([float(r["aum_krw_bn"]) for r in data], [float(r["overall"]) * 100 for r in data], color=color, lw=2.4, marker="o", ms=4, label=label)
    ax.axhline(80, color=INK, lw=0.9, ls=(0, (3, 3)))
    ax.axvline(100, color=GRID, lw=1)
    ax.set(xlim=(0, 155), ylim=(30, 102), xlabel="Capital per leg (KRW billion)", ylabel="Estimated executable order value (%)")
    ax.set_title("A capacity trade-off, not a free lunch", loc="left", fontsize=17, pad=30)
    ax.text(0, 1.025, "5 trading days  |  10% of 21-day average daily traded value", transform=ax.transAxes, color=MUTED, fontsize=9)
    ax.legend(loc="lower left", frameon=False, fontsize=9)
    pair = {r["method"]: r for r in rows if r["aum_krw_bn"] == "100" and r["days"] == "5"}
    for i, (method, color) in enumerate([("minvar", GRAY), ("final", BURGUNDY)]):
        values = [float(pair[method]["long"]) * 100, float(pair[method]["short"]) * 100]
        x = [j + (i - 0.5) * 0.32 for j in range(2)]
        bars.bar(x, values, width=0.29, color=color)
        for xx, yy in zip(x, values): bars.text(xx, yy + 2, f"{yy:.1f}%", ha="center", fontsize=10, color=color, weight="bold")
    bars.set(xticks=[0, 1], xticklabels=["Long orders", "Short orders"], ylim=(0, 103))
    bars.axhline(80, color=INK, lw=0.9, ls=(0, (3, 3)))
    bars.set_title("KRW 100bn per leg", fontsize=12, pad=30)
    for area in (ax, bars): style(area)
    fig.text(0.09, 0.005, "Period-wide order-value-weighted estimates, NOT actual fills or a guarantee in every month.\nUnfilled orders are not modeled in the reported portfolio return path. Capacity source: archived v7/v8 study.", color=MUTED, fontsize=8.5)
    fig.subplots_adjust(bottom=0.23, top=0.80, wspace=0.28)
    save(fig, "capacity")


def attribution_figure():
    trials = review.records("results/control_trials.csv")
    comparisons = {r["comparison"]: r for r in review.records("results/attribution_comparison.csv") if r["period"] == "full"}
    fig, (ax, bars) = plt.subplots(1, 2, figsize=(12, 4.7), gridspec_kw={"width_ratios": [1.25, 1]})
    actual = float(comparisons["both_final"]["actual_Sharpe"])
    controls = [float(r["Sharpe"]) for r in trials if r["control"] == "both_final"]
    ax.hist(controls, bins=18, color="#D9DEE5", edgecolor="white")
    ax.axvline(actual, color=BURGUNDY, lw=2.6)
    ax.text(actual - 0.025, ax.get_ylim()[1] * 0.85, f"Actual\n{actual:.3f}", color=BURGUNDY, ha="right", fontsize=11, weight="bold")
    ax.set(xlim=(-0.2, 1.4), xlabel="After-cost Sharpe (CD91 deducted)", ylabel="Matched control portfolios")
    ax.set_title("Do the selected names still matter?", loc="left", fontsize=17, pad=30)
    ax.text(0, 1.025, "200 matched controls  |  Both signals replaced  |  Final weighting", transform=ax.transAxes, color=MUTED, fontsize=9)
    labels = ["Both replaced", "SUR replaced", "DTC replaced", "Actual portfolio"]
    values = [float(comparisons[k]["control_median_Sharpe"]) for k in ("both_final", "long_final", "short_final")] + [actual]
    bars.barh(range(4), values, color=["#CFD5DD", BLUE, TEAL, BURGUNDY], height=0.55)
    bars.set(yticks=range(4), yticklabels=labels, xlim=(0, 1.46), xlabel="Median control Sharpe / actual Sharpe")
    bars.invert_yaxis()
    for k, v in enumerate(values): bars.text(v + 0.035, k, f"{v:.3f}", va="center", fontsize=10)
    bars.set_title("One-leg and two-leg replacements", fontsize=12, pad=30)
    for area in (ax, bars): style(area)
    bars.grid(axis="y", visible=False); bars.grid(axis="x", color=GRID)
    fig.text(0.08, 0.015, "Same weighting rules; peers matched on industry, size and liquidity (not identical sector weights or beta).\nRetrospective attribution, NOT an independent out-of-sample test or a causal decomposition of total alpha.", fontsize=8.5, color=MUTED)
    fig.subplots_adjust(bottom=0.24, top=0.80, wspace=0.48)
    save(fig, "attribution")


def exposure_figure():
    rows = review.records("results/exposure.csv")
    dates = [datetime.fromisoformat(r["settlement_date"]) for r in rows]
    fig, axes = plt.subplots(2, 1, figsize=(12, 4.9), sharex=True, gridspec_kw={"hspace": 0.35})
    for area, key, label in [(axes[0], "gross", "Gross exposure (%)"), (axes[1], "net", "Net exposure (%)")]:
        area.plot(dates, [100 * float(r["entry_" + key]) for r in rows], color=BURGUNDY, lw=1.9, label="Entry")
        area.plot(dates, [100 * float(r["month_end_" + key]) for r in rows], color=BLUE, lw=1, alpha=0.8, label="Month-end drift")
        area.set_ylabel(label)
        style(area)
    axes[0].set_title("Dollar-neutral at entry is not constant exposure", loc="left", fontsize=17, pad=18)
    axes[0].legend(frameon=False, ncol=2, fontsize=9, loc="upper left")
    axes[1].xaxis.set_major_locator(mdates.YearLocator())
    axes[1].xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    fig.text(0.125, 0.01, "Gross 200% / net 0% at entry in short-active months; gross 100% / net +100% in ban months.\nMonth-end series is an archived exposure estimate. Dollar neutrality is not beta neutrality.", color=MUTED, fontsize=8.5)
    fig.subplots_adjust(bottom=0.2, top=0.86)
    save(fig, "exposure")


def main():
    review.audit()
    setup()
    performance_figure()
    capacity_figure()
    attribution_figure()
    exposure_figure()
    print("Regenerated four figures from archived aggregate results. No new backtest run.")


if __name__ == "__main__":
    main()
