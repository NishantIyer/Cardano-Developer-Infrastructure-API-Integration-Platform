"""Generate a deterministic capacity-plan document from synthetic workload inputs."""

from __future__ import annotations

import json
from dataclasses import dataclass


@dataclass
class CapacityInput:
    avg_rps: int
    peak_rps: int
    monthly_growth_pct: float
    target_availability: float


def estimate_replicas(input_data: CapacityInput) -> dict:
    baseline = max(2, int(input_data.avg_rps / 120))
    peak = max(baseline, int(input_data.peak_rps / 100))
    projected_peak = int(peak * (1 + input_data.monthly_growth_pct / 100))
    return {
        'baseline_replicas': baseline,
        'peak_replicas': peak,
        'next_month_peak_replicas': projected_peak,
    }


def build_plan(input_data: CapacityInput) -> dict:
    replicas = estimate_replicas(input_data)
    return {
        'input': input_data.__dict__,
        'replicas': replicas,
        'notes': [
            'maintain minimum two replicas per service',
            'scale gateway and integration-layer in lockstep for read-heavy traffic',
            'review forecasting weekly during growth periods',
        ],
    }


if __name__ == '__main__':
    data = CapacityInput(avg_rps=220, peak_rps=680, monthly_growth_pct=12.5, target_availability=99.9)
    print(json.dumps(build_plan(data), indent=2))
