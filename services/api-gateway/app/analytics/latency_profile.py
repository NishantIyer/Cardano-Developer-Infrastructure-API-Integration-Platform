from __future__ import annotations

from dataclasses import dataclass
from statistics import mean


@dataclass
class LatencyWindow:
    name: str
    samples: list[float]


@dataclass
class LatencyProfile:
    p50: float
    p95: float
    p99: float
    average: float
    max_value: float


def percentile(samples: list[float], value: float) -> float:
    if not samples:
        return 0.0
    ordered = sorted(samples)
    position = max(0, min(len(ordered) - 1, int((len(ordered) - 1) * value)))
    return ordered[position]


def build_profile(samples: list[float]) -> LatencyProfile:
    if not samples:
        return LatencyProfile(0.0, 0.0, 0.0, 0.0, 0.0)
    return LatencyProfile(
        p50=percentile(samples, 0.50),
        p95=percentile(samples, 0.95),
        p99=percentile(samples, 0.99),
        average=mean(samples),
        max_value=max(samples),
    )


def profile_windows(windows: list[LatencyWindow]) -> dict[str, dict]:
    return {
        window.name: build_profile(window.samples).__dict__
        for window in windows
    }


def latency_health(profile: LatencyProfile, target_p95: float) -> dict:
    return {
        'target_p95': target_p95,
        'actual_p95': profile.p95,
        'delta': profile.p95 - target_p95,
        'healthy': profile.p95 <= target_p95,
    }
