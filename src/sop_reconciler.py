"""Reconciles S&OP plan versions (V1 -> V2 -> Actual) and validates stock waterfall balances."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Dict, List


@dataclass(frozen=True)
class SopCycleRecord:
    year_month: str
    region: str
    family: str
    opening_stock: float
    inbound_receipts: float
    plan_v1_qty: float
    plan_v2_qty: float
    actual_consumption: float
    reported_closing_stock: float


SYNTHETIC_CYCLES: List[SopCycleRecord] = [
    SopCycleRecord("2026-01", "Region-A", "Conductors", 1000.0, 420.0, 500.0, 520.0, 510.0, 910.0),
    SopCycleRecord("2026-02", "Region-A", "Conductors", 910.0, 480.0, 510.0, 560.0, 540.0, 850.0),
    SopCycleRecord("2026-01", "Region-B", "Transformers", 250.0, 90.0, 110.0, 100.0, 95.0, 245.0),
    SopCycleRecord("2026-02", "Region-B", "Transformers", 245.0, 120.0, 105.0, 130.0, 125.0, 240.0),
]


def reconcile_sop_cycles(records: List[SopCycleRecord]) -> Dict[str, Any]:
    rows_out = []
    waterfall_discrepancies = 0
    for r in records:
        expected_closing = round(r.opening_stock + r.inbound_receipts - r.actual_consumption, 2)
        balance_gap = round(r.reported_closing_stock - expected_closing, 2)
        if abs(balance_gap) > 0.01:
            waterfall_discrepancies += 1
        drift_v1_v2 = round(((r.plan_v2_qty - r.plan_v1_qty) / r.plan_v1_qty) * 100.0, 2) if r.plan_v1_qty > 0 else 0.0
        adherence_v2 = round((1.0 - abs(r.actual_consumption - r.plan_v2_qty) / r.plan_v2_qty) * 100.0, 2) if r.plan_v2_qty > 0 else 0.0
        rows_out.append(
            {
                "year_month": r.year_month,
                "region": r.region,
                "family": r.family,
                "plan_drift_v1_v2_pct": drift_v1_v2,
                "adherence_to_v2_pct": max(0.0, adherence_v2),
                "expected_closing_stock": expected_closing,
                "reported_closing_stock": r.reported_closing_stock,
                "waterfall_balance_gap": balance_gap,
                "waterfall_balanced": abs(balance_gap) <= 0.01,
            }
        )

    avg_adherence = round(sum(x["adherence_to_v2_pct"] for x in rows_out) / len(rows_out), 2) if rows_out else 0.0
    return {
        "dataset_type": "100_PERCENT_SYNTHETIC_DEMO",
        "records_evaluated": len(rows_out),
        "waterfall_discrepancies": waterfall_discrepancies,
        "average_plan_adherence_pct": avg_adherence,
        "details": rows_out,
    }


if __name__ == "__main__":
    print(json.dumps(reconcile_sop_cycles(SYNTHETIC_CYCLES), indent=2))
