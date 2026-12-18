"""Saved-result integrity checks; not a test of future investment performance."""
from pathlib import Path
import importlib.util
import json
import math
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import review


class ReviewTests(unittest.TestCase):
    def test_compounding(self):
        self.assertAlmostEqual(review.nav([0.1, -0.1])[-1], 0.99)

    def test_initial_capital_is_in_drawdown(self):
        self.assertAlmostEqual(review.drawdowns([-0.2, 0.1])[1], -0.2)

    def test_archived_mdd_anchor_is_explicit(self):
        normal = review.performance([-0.2, 0.1], [0.0, 0.0])
        archived = review.performance([-0.2, 0.1], [0.0, 0.0], include_initial=False)
        self.assertAlmostEqual(normal['MDD'], -0.2)
        self.assertAlmostEqual(archived['MDD'], 0.0)

    def test_invalid_return_is_rejected(self):
        for value in (-1, -1.1, math.nan, math.inf):
            with self.assertRaises(ValueError):
                review.nav([value])

    def test_unequal_samples_are_rejected(self):
        with self.assertRaises(ValueError):
            review.performance([0.1, 0.2], [0.0])

    def test_undefined_sharpe_is_rejected(self):
        with self.assertRaises(ValueError):
            review.performance([0.1, 0.1], [0.0, 0.0])

    def test_saved_results_reconcile(self):
        result = review.audit()
        self.assertEqual(result["months"], 116)
        self.assertEqual(result["short_months"], 86)
        self.assertLess(result["max_cost_reconciliation_error"], 1e-10)

    def test_dates_are_ordered_and_unique(self):
        rows = review.records("results/monthly_returns.csv")
        dates = [row["settlement_date"] for row in rows]
        self.assertEqual(dates, sorted(set(dates)))
        self.assertEqual(dates[-1], "2026-09-01")
        self.assertTrue(all(row["signal_date"] < row["settlement_date"] for row in rows))

    def test_exposure_and_ban_regimes(self):
        rows = review.records("results/monthly_returns.csv")
        for row in rows:
            self.assertAlmostEqual(float(row["long_exposure"]), 1.0)
            short = float(row["short_exposure"])
            self.assertAlmostEqual(short, 1.0 if short > 0.5 else 0.0)

    def test_capacity_estimates_are_valid(self):
        rows = review.records("results/capacity_estimates.csv")
        for row in rows:
            for key in ("overall", "long", "short", "months_below_80_share"):
                self.assertGreaterEqual(float(row[key]), 0)
                self.assertLessEqual(float(row[key]), 1)
        pair = {r["method"]: r for r in rows if r["aum_krw_bn"] == "100" and r["days"] == "5"}
        self.assertAlmostEqual(float(pair["final"]["overall"]), 0.8102526573092274)
        self.assertGreater(float(pair["final"]["months_below_80_share"]), 0)

    def test_all_seven_controls_have_200_trials(self):
        counts = {}
        for row in review.records("results/control_trials.csv"):
            counts[row["control"]] = counts.get(row["control"], 0) + 1
        self.assertEqual(len(counts), 7)
        self.assertTrue(all(value == 200 for value in counts.values()))

    def test_runner_import_does_not_require_licensed_data(self):
        spec = importlib.util.spec_from_file_location("runner", ROOT / "run_backtest.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.assertEqual(len(module.REQUIRED), 15)

    def test_notebooks_are_valid_json(self):
        for path in (ROOT / "notebooks").glob("*.ipynb"):
            notebook = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(notebook["nbformat"], 4)
            self.assertTrue(notebook["cells"])
            for cell in notebook["cells"]:
                if cell["cell_type"] == "code":
                    for output in cell.get("outputs", []):
                        self.assertNotEqual(output.get("output_type"), "error")


if __name__ == "__main__":
    unittest.main()
