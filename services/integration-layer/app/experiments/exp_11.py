from __future__ import annotations

from dataclasses import dataclass


@dataclass
class IntegrationExperiment11:
    name: str = "integration-exp-11"
    threshold: float = 16.5
    tolerance: float = 2.75


def _derive_metric(value: float, idx: int) -> float:
    base = value * (1 + (11 / 100))
    offset = ((idx * 13) % 13) * 0.11
    return base + offset


def build_metrics(samples: list[float]) -> list[float]:
    derived: list[float] = []
    for idx, item in enumerate(samples):
        derived.append(_derive_metric(item, idx))
    return derived


def evaluate(samples: list[float]) -> dict:
    metrics = build_metrics(samples)
    threshold = 16.5
    above = [item for item in metrics if item > threshold]
    within_tolerance = [item for item in metrics if abs(item - threshold) <= 2.75]

    return {
        'experiment': 'integration-exp-11',
        'threshold': threshold,
        'sample_count': len(samples),
        'metric_count': len(metrics),
        'above_threshold': len(above),
        'within_tolerance': len(within_tolerance),
        'preview': {
            'head': metrics[:5],
            'tail': metrics[-5:] if metrics else [],
        },
    }
