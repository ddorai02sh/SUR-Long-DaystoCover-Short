"""Plot archived sensitivity and result diagnostics. No new portfolio simulations."""
from __future__ import annotations
from collections import defaultdict
from datetime import datetime
import math
from pathlib import Path
import statistics
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import review
from scripts.build_figures import setup, save, style, BURGUNDY, TEAL, GRAY, BLUE, MUTED, INK, GRID
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


def parameter_sensitivity():
    groups = defaultdict(list)
    for row in review.records("results/parameter_sensitivity.csv"):
        groups[row["parameter"]].append(row)
    fig, axes = plt.subplots(3, 4, figsize=(14, 9.2))
    for ax, (_, rows) in zip(axes.flat, groups.items()):
        values = [float(row["Sharpe"]) for row in rows]
        ax.plot(range(len(rows)), values, color=BLUE, lw=1.5, marker="o", ms=4)
        base = next(k for k, row in enumerate(rows) if row["is_default"] == "true")
        ax.scatter([base], [values[base]], color=BURGUNDY, s=65, zorder=4)
        ax.axhline(values[base], color=GRAY, ls=(0, (2, 3)), lw=0.8)
        labels = [r["value_label"].replace("SUR ", "SUR\n").replace("Raw revision", "Raw\nrevision") if r["parameter"] == "SM" else r["value_label"] for r in rows]
        ax.set(xticks=range(len(rows)), xticklabels=labels, ylim=(0.99, 1.43))
        ax.set_title(rows[0]["parameter_name"], fontsize=10.5, loc="left", pad=10)
        ax.tick_params(axis="x", labelsize=8.5)
        ax.tick_params(axis="y", labelsize=8)
        style(ax)
    axes.flat[-1].axis("off")
    axes.flat[-1].text(0, .94, "Read the trade-offs", transform=axes.flat[-1].transAxes, va="top", fontsize=14, weight="bold", color=INK)
    axes.flat[-1].text(0, .72, "Red: selected v8 value\nBlue: tested alternatives\nDashed: baseline Sharpe", transform=axes.flat[-1].transAxes, va="top", fontsize=10, color=MUTED, linespacing=1.5)
    axes.flat[-1].text(0, .28, "Higher historical Sharpe\ndoes not imply better\nexecution or future returns.", transform=axes.flat[-1].transAxes, va="top", fontsize=9, color=MUTED, linespacing=1.4)
    fig.suptitle("One change at a time: 44 archived parameter runs", x=0.125, y=0.99, ha="left", fontsize=21, weight="bold")
    fig.text(0.125, 0.945, "After-cost, CD91-deducted Sharpe  |  One parameter family changed per run", fontsize=11, color=MUTED)
    fig.text(0.125, 0.015, "Full-sample retrospective sensitivity, NOT independent OOS. Other rules fixed to the archived v8 baseline.\nRebalance intervals are months; EWMA half-life is trading days. Industry caps include the engine's feasibility relaxation.", fontsize=9, color=MUTED)
    fig.subplots_adjust(top=0.88, bottom=0.11, hspace=0.62, wspace=0.32)
    save(fig, "parameter_sensitivity")


def blend_sensitivity():
    rows = review.records("results/blend_sensitivity.csv")
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    for ax, side, fixed, selected in [(axes[0], "long", "short", .65), (axes[1], "short", "long", .70)]:
        target = .70 if fixed == "short" else .65
        data = sorted([r for r in rows if abs(float(r[fixed + "_blend"]) - target) < 1e-8], key=lambda r: float(r[side + "_blend"]))
        x = [float(r[side + "_blend"]) for r in data]
        ax.plot(x, [float(r["Sharpe"]) for r in data], color=BURGUNDY, marker="o", ms=4, lw=2, label="Portfolio Sharpe")
        ax.set(xlabel=f"{side.title()} liquidity-blend coefficient", ylim=(1.12, 1.40), ylabel="Portfolio Sharpe")
        ax.set_title(f"Vary {side} blend; {fixed} fixed at {target:.2f}", loc="left", fontsize=12, pad=20)
        ax.axvline(selected, color=GRAY, lw=1, ls=(0, (2, 3)))
        right = ax.twinx()
        right.plot(x, [100 * float(r[side + "_capacity"]) for r in data], color=TEAL, marker="s", ms=4, lw=1.6, label=f"{side.title()} capacity estimate")
        right.axhline(80, color=TEAL, alpha=.45, lw=1, ls=(0, (3, 3)))
        right.set(ylim=(40, 100), ylabel="Estimated order value executable (%)")
        right.tick_params(colors=TEAL, length=0)
        right.spines["right"].set_visible(False)
        selected_row = next(r for r in data if abs(float(r[side + "_blend"]) - selected) < 1e-8)
        ax.scatter([selected], [float(selected_row["Sharpe"])], marker="*", s=180, color=BURGUNDY, edgecolors="white", zorder=5)
        style(ax)
        if side == "long":
            lines = ax.get_lines()[:1] + right.get_lines()[:1]
            fig.legend(lines, ["Portfolio Sharpe", "Relevant-leg capacity estimate"], loc="lower center", bbox_to_anchor=(.5,.15), ncol=2, frameon=False, fontsize=10)
    fig.suptitle("The liquidity blend buys capacity, not a free Sharpe increase", x=.125, y=.99, ha="left", fontsize=17, weight="bold")
    fig.text(.125,.02,"11 archived coefficient pairs; the shared selected pair is (0.65, 0.70). Capacity: KRW 100bn per leg, 10% ADV x 5 days.\nThe selected coefficients are the first tested points clearing an 80% period-wide estimate, not a monthly fill guarantee or a future optimum.", color=MUTED, fontsize=8.5)
    fig.subplots_adjust(top=.80,bottom=.32,wspace=.58)
    save(fig,"blend_sensitivity")


def anchored_comparison():
    rows=review.records("results/anchored_comparison.csv")
    fig,axes=plt.subplots(1,2,figsize=(12,5),sharey=True)
    for ax,train,test,title in [(axes[0],"S1","S2","Select on S1; inspect S2"),(axes[1],"S12","S3","Select on S1+S2; inspect S3")]:
        ordered=sorted(rows,key=lambda r:float(r[test]),reverse=True)
        values=[float(r[test]) for r in ordered]
        ax.scatter(range(1,len(rows)+1),values,color="#CCD3DC",s=25)
        ax.axhline(statistics.median(values),color=GRAY,ls="--",lw=1)
        winner=max(rows,key=lambda r:float(r[train]))["configuration_id"]
        for label,color in [("Final v8 liquidity blend",BURGUNDY),("v7 min-variance baseline",TEAL)]:
            k=next(k for k,r in enumerate(ordered) if r["label"]==label)
            ax.scatter([k+1],[values[k]],s=95,color=color,zorder=4,label=f"{label}: {values[k]:.2f}")
        k=next(k for k,r in enumerate(ordered) if r["configuration_id"]==winner)
        ax.scatter([k+1],[values[k]],s=120,facecolor="none",edgecolor=INK,lw=1.5,zorder=5,label=f"Training winner {winner}: {values[k]:.2f}")
        ax.set(title=title,xlabel=f"Later-block Sharpe rank ({len(rows)} archived variants)",ylim=(.05,1.95),xlim=(0,len(rows)+2))
        style(ax); ax.legend(frameon=False,fontsize=8,loc="lower left")
    axes[0].set_ylabel("Later-block Sharpe; archived two-start averages")
    fig.suptitle("Historical anchored comparison, with hindsight caveats",x=.125,y=.99,ha="left",fontsize=18,weight="bold")
    fig.text(.125,.025,"Signal-month blocks: S1 Dec 2016-Jan 2020; S2 Feb 2020-Apr 2023; S3 May 2023-Jul 2026.\n66 archived variants. These blocks had already been inspected during research; this is NOT a claim of untouched OOS performance.",color=MUTED,fontsize=9)
    fig.subplots_adjust(top=.80,bottom=.25,wspace=.18)
    save(fig,"anchored_comparison")


def signal_quintiles():
    rows=review.records("results/signal_quintiles.csv")
    fig,axes=plt.subplots(1,2,figsize=(12,4.6))
    for ax,signal,color,months in [(axes[0],"SUR",BURGUNDY,116),(axes[1],"DTC",BLUE,86)]:
        data=[r for r in rows if r["signal"]==signal and r["quintile"] in ["Q1","Q2","Q3","Q4","Q5"]]
        values=[100*float(r["CAGR"]) for r in data]
        ax.bar(range(5),values,color=["#CFD5DD"]*4+[color],width=.65)
        span=max(values)-min(values)
        for k,value in enumerate(values):
            ax.text(k,value+(span*.04 if value>=0 else -span*.04),f"{value:.1f}%",ha="center",va="bottom" if value>=0 else "top",fontsize=11,color=color if k==4 else MUTED)
        ax.axhline(0,color=GRAY,lw=.8)
        ax.set(xticks=range(5),xticklabels=["Q1\nLow","Q2","Q3","Q4","Q5\nHigh"],ylabel="Stock-basket CAGR (%)",ylim=(min(0,min(values))-max(1,span*.15),max(values)+max(2,span*.2)))
        ax.set_title(f"{signal} quintiles | {months} observed months",loc="left",fontsize=13,pad=18)
        style(ax)
    fig.suptitle("Signal diagnostics before portfolio weighting",x=.125,y=.99,ha="left",fontsize=19,weight="bold")
    fig.text(.125,.015,"Archived equal-weight stock-basket diagnostics, before strategy-level trading and borrow costs. DTC bars are stock LONG returns, not short P&L.\nDTC uses short-active KOSPI200 months; geometric annualization concatenates those observed months, not a continuous investable full-period NAV.",color=MUTED,fontsize=8.5)
    fig.subplots_adjust(top=.80,bottom=.25,wspace=.25)
    save(fig,"signal_quintiles")


def annual_returns():
    groups=defaultdict(list)
    for row in review.records("results/monthly_returns.csv"):
        groups[row["holding_month"][:4]].append(row)
    fig,ax=plt.subplots(figsize=(12,4.3)); years=list(groups)
    for offset,key,label,color in [(-.18,"final_return","Final portfolio",BURGUNDY),(.18,"kospi200_tr_proxy_return","Reconstructed K200 TR proxy",BLUE)]:
        values=[100*(math.prod(1+float(r[key]) for r in groups[y])-1) for y in years]
        ax.bar([k+offset for k in range(len(years))],values,width=.33,label=label,color=color)
    ax.set(xticks=range(len(years)),xticklabels=[y+"*" if len(groups[y])<12 else y for y in years],ylabel="Holding-year return (%)")
    ax.axhline(0,color=GRAY,lw=.8);style(ax);ax.legend(frameon=False,fontsize=10,loc="upper left")
    ax.set_title("Returns depend on the market regime",loc="left",fontsize=18,pad=18)
    fig.text(.125,.015,"*2026 covers January-August only. Monthly fund-level snapshots; costs included in portfolio returns.\nTR benchmark is a reconstructed proxy, not the official index. No inference of future regime performance is implied.",color=MUTED,fontsize=8.5)
    fig.subplots_adjust(bottom=.24,top=.86)
    save(fig,"annual_returns")


def rolling_risk():
    rows=review.records("results/monthly_returns.csv");costs=review.records("results/monthly_costs.csv")
    dates=[datetime.fromisoformat(r["settlement_date"]) for r in rows]
    lines=[("Final portfolio",[float(r["final_return"]) for r in rows],BURGUNDY),
           ("Long basket (gross)",[float(r["long_gross"]) for r in costs],"#C28C94"),
           ("Short basket (gross)",[float(c["short_gross"]) if float(r["short_exposure"])>0 else None for c,r in zip(costs,rows)],TEAL),
           ("Reconstructed K200 TR proxy",[float(r["kospi200_tr_proxy_return"]) for r in rows],BLUE)]
    fig,ax=plt.subplots(figsize=(12,4.3))
    for label,values,color in lines:
        rolling=[]
        for k in range(len(values)):
            window=[v for v in values[max(0,k-11):k+1] if v is not None]
            rolling.append(statistics.stdev(window)*math.sqrt(12)*100 if len(window)>=9 else math.nan)
        ax.plot(dates,rolling,label=label,color=color,lw=2.4 if label=="Final portfolio" else 1.3)
    style(ax);ax.set_ylabel("Annualized rolling volatility (%)")
    ax.xaxis.set_major_locator(mdates.YearLocator());ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.legend(frameon=False,ncol=2,fontsize=9,loc="upper left")
    ax.set_title("A portfolio is not a constant-risk object",loc="left",fontsize=18,pad=18)
    fig.text(.125,.015,"12-month windows, minimum nine valid observations; short-basket observations are missing during bans.\nLeg series are gross; final portfolio includes modeled costs. Short-basket volatility is insensitive to flipping its return sign.",color=MUTED,fontsize=8.5)
    fig.subplots_adjust(bottom=.24,top=.86)
    save(fig,"rolling_risk")


def main():
    setup()
    for fn in (parameter_sensitivity,blend_sensitivity,anchored_comparison,signal_quintiles,annual_returns,rolling_risk): fn()
    print("Regenerated six archived-result diagnostics. No new strategy or sensitivity simulations.")


if __name__=="__main__": main()
