def within_threshold(value: float, threshold: float) -> bool:
    return value <= threshold


def percentage_change(current: float, previous: float) -> float:
    if previous == 0:
        return 0.0
    return ((current - previous) / previous) * 100.0
