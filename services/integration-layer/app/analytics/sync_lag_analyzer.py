from __future__ import annotations


def trend(values: list[int]) -> str:
    if len(values) < 2:
        return 'flat'
    if values[-1] > values[0]:
        return 'worsening'
    if values[-1] < values[0]:
        return 'improving'
    return 'flat'


def lag_health(values: list[int], threshold_seconds: int = 120) -> dict:
    current = values[-1] if values else 0
    return {
        'current_lag_seconds': current,
        'threshold_seconds': threshold_seconds,
        'within_threshold': current <= threshold_seconds,
        'trend': trend(values),
        'window_min': min(values) if values else 0,
        'window_max': max(values) if values else 0,
    }
