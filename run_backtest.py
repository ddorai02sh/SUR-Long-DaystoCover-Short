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
    serial = {key: value.item() if hasattr(value, "item") else value
              for key, value in summary.items()}
    (output / "performance.json").write_text(
        json.dumps(serial, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    print(json.dumps(serial, ensure_ascii=False, indent=2, default=str))
    print("Saved results/local_run/. Target-weight full execution is assumed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
