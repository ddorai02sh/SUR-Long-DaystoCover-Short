"""Check local inputs and run the unmodified v8 research engine."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "3_processed_data"
REQUIRED = (
    "px_close_tr.parquet", "mktcap.parquet", "tradeval.parquet",
    "short_bal.parquet", "index_px.parquet", "ff3.parquet",
    "eps_rev_fy1.parquet", "eps_rev_fy2.parquet",
    "fn_ig27_monthly.parquet", "cd91.parquet",
    "k200_member_monthly.parquet", "overheat.parquet",
    "stock_names.csv", "kospi200_kosdaq150_membership.csv",
    "industry_fill.csv",
)

# Keep the shared engine unchanged while presenting its output keys in English.
METRIC_NAMES = {
    "누적": "cumulative_return", "CAGR": "CAGR", "연변동성": "annual_volatility",
    "Sharpe(CD91차감)": "sharpe_cd91", "Sortino": "Sortino", "MDD": "MDD",
    "MDD구간(신호월)": "mdd_interval_signal_months", "최악의달": "worst_month",
    "최고의달": "best_month", "월승률(>0)": "positive_month_fraction",
    "Calmar": "Calmar", "개월": "months",
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-data", action="store_true",
                        help="Check required filenames without loading data or dependencies.")
    args = parser.parse_args()
    missing = [name for name in REQUIRED if not (INPUT / name).is_file()]
    if missing:
        print("Local research data are not included. Required files are missing:")
        for name in missing:
            print(f"  - {name}")
        print("See docs/DATA.md. No backtest has been run.")
        return 2
    if args.check_data:
        print("Required files exist. Contents, schemas and dates have NOT been validated.")
        return 0

    sys.path.insert(0, str(ROOT / "4_code"))
    import strategy_v8 as engine

    data = engine.load_data()
    monthly, _holdings, stops, _shrinkage = engine.run_backtest(data)
    total = monthly["ex"] + monthly["rf"]
    summary = engine.perf(total, monthly["rf"])
    output = ROOT / "results" / "local_run"
    output.mkdir(parents=True, exist_ok=True)
    monthly.to_csv(output / "monthly.csv", encoding="utf-8-sig")
    if not stops.empty:
        stops.to_csv(output / "stop_events.csv", index=False, encoding="utf-8-sig")
    # Convert NumPy scalar values before JSON serialization.
    serial = {METRIC_NAMES.get(key, key): value.item() if hasattr(value, "item") else value
              for key, value in summary.items()}
    (output / "performance.json").write_text(
        json.dumps(serial, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    print(json.dumps(serial, ensure_ascii=False, indent=2, default=str))
    print("Saved results/local_run/. Target-weight full execution is assumed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
