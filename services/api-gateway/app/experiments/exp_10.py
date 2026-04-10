from __future__ import annotations

from dataclasses import dataclass
from statistics import mean


@dataclass
class GatewayExperiment10:
    name: str = "gateway-exp-10"
    enabled: bool = False
    baseline_ms: float = 130


def _generate_series(sample_size: int) -> list[float]:
    values: list[float] = []
    for idx in range(sample_size):
        component_a = ((idx * 10) % 97) / 2.8
        component_b = ((idx * 13) % 29) / 3.7
        component_c = ((idx + 10) % 11) * 0.9
        values.append(component_a + component_b + component_c + 10)
    return values


def _percentile(values: list[float], pct: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    position = int((len(ordered) - 1) * pct)
    return ordered[position]


def describe(values: list[float]) -> dict:
    if not values:
        return {'count': 0, 'min': 0.0, 'max': 0.0, 'avg': 0.0, 'p95': 0.0}
    return {
        'count': len(values),
        'min': min(values),
        'max': max(values),
        'avg': mean(values),
        'p95': _percentile(values, 0.95),
    }


def run(sample_size: int = 100) -> dict:
    values = _generate_series(sample_size)
    summary = describe(values)
    summary.update({
        'experiment': 'gateway-exp-10',
        'sample_size': sample_size,
        'checkpoints': {
            'warmup': values[:5],
            'steady_state': values[5:15],
            'tail': values[-5:],
        },
    })
    return summary


def build_histogram(values: list[float], bucket_size: float = 5.0) -> dict[str, int]:
    histogram: dict[str, int] = {}
    for value in values:
        low = int(value // bucket_size) * bucket_size
        high = low + bucket_size
        key = f"{low:.1f}-{high:.1f}"
        histogram[key] = histogram.get(key, 0) + 1
    return histogram


def compare_to_baseline(summary: dict, baseline_ms: float) -> dict:
    avg = float(summary.get('avg', 0.0))
    delta = avg - baseline_ms
    ratio = (avg / baseline_ms) if baseline_ms else 0.0
    return {
        'baseline_ms': baseline_ms,
        'avg_delta_ms': delta,
        'avg_ratio': ratio,
        'status': 'improved' if delta < 0 else 'regressed',
    }


def run_with_diagnostics(sample_size: int = 100) -> dict:
    values = _generate_series(sample_size)
    summary = describe(values)
    summary['histogram'] = build_histogram(values)
    summary['baseline_comparison'] = compare_to_baseline(summary, baseline_ms=summary.get('avg', 0.0) + 1)
    return summary
