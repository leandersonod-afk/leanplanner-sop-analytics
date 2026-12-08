"""Unit tests for LeanPlanner S&OP variation & waterfall reconciliation."""

import unittest
from pathlib import Path

from src.sop_reconciler import SYNTHETIC_CYCLES, SopCycleRecord, reconcile_sop_cycles


class TestLeanPlannerSop(unittest.TestCase):
    def test_01_synthetic_cycles_balance_cleanly(self) -> None:
        res = reconcile_sop_cycles(SYNTHETIC_CYCLES)
        self.assertEqual(res["records_evaluated"], 4)
        self.assertEqual(res["waterfall_discrepancies"], 0)
        self.assertGreater(res["average_plan_adherence_pct"], 90.0)

    def test_02_detects_inventory_waterfall_discrepancy(self) -> None:
        bad = [SopCycleRecord("2026-03", "Region-X", "Meters", 500.0, 100.0, 200.0, 200.0, 150.0, 400.0)]
        res = reconcile_sop_cycles(bad)
        self.assertEqual(res["waterfall_discrepancies"], 1)
        self.assertEqual(res["details"][0]["waterfall_balance_gap"], -50.0)

    def test_03_tmdl_semantic_definition_uses_divide_and_var(self) -> None:
        tmdl = (Path(__file__).resolve().parent.parent / "powerbi" / "tmdl" / "FactPlanVariation.tmdl").read_text(encoding="utf-8")
        self.assertIn("VAR ", tmdl)
        self.assertIn("DIVIDE(", tmdl)


if __name__ == "__main__":
    unittest.main()
