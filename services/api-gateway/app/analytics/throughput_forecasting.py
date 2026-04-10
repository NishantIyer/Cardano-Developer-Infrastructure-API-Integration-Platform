from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ThroughputPoint:
    minute: int
    requests: int


@dataclass
class ThroughputForecast:
    horizon_minutes: int
    projected_requests: list[int]


def rolling_average(series: list[int], window: int = 5) -> list[float]:
    if not series:
        return []
    output: list[float] = []
    for idx in range(len(series)):
        left = max(0, idx - window + 1)
        current = series[left : idx + 1]
        output.append(sum(current) / len(current))
    return output


def linear_projection(last_value: float, slope: float, horizon: int) -> list[int]:
    return [max(0, int(last_value + slope * step)) for step in range(1, horizon + 1)]


def forecast(points: list[ThroughputPoint], horizon_minutes: int = 30) -> ThroughputForecast:
    history = [point.requests for point in points]
    if not history:
        return ThroughputForecast(horizon_minutes, [0] * horizon_minutes)

    smoothed = rolling_average(history)
    slope = 0.0
    if len(smoothed) >= 2:
        slope = smoothed[-1] - smoothed[-2]

    projected = linear_projection(smoothed[-1], slope, horizon_minutes)
    return ThroughputForecast(horizon_minutes=horizon_minutes, projected_requests=projected)
