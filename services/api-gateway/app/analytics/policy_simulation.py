from __future__ import annotations

from dataclasses import dataclass


@dataclass
class PolicyScenario:
    name: str
    rate_limit: int
    cache_ttl_seconds: int
    auth_required: bool


@dataclass
class SimulationResult:
    scenario: str
    blocked_requests: int
    cache_hit_rate: float
    auth_rejections: int


def simulate_policy(
    scenario: PolicyScenario,
    request_volume: int,
    unique_keys: int,
    missing_auth_ratio: float,
) -> SimulationResult:
    blocked = max(0, request_volume - scenario.rate_limit)
    auth_rejections = int(request_volume * missing_auth_ratio) if scenario.auth_required else 0

    cache_hit_rate = 0.0
    if unique_keys > 0:
        cache_hit_rate = max(0.0, min(0.95, 1 - (unique_keys / max(request_volume, 1))))
        cache_hit_rate *= 1 + min(0.4, scenario.cache_ttl_seconds / 100)
        cache_hit_rate = min(cache_hit_rate, 0.98)

    return SimulationResult(
        scenario=scenario.name,
        blocked_requests=blocked,
        cache_hit_rate=cache_hit_rate,
        auth_rejections=auth_rejections,
    )


def compare_scenarios(scenarios: list[PolicyScenario], request_volume: int) -> list[dict]:
    output: list[dict] = []
    for scenario in scenarios:
        result = simulate_policy(
            scenario=scenario,
            request_volume=request_volume,
            unique_keys=max(1, request_volume // 10),
            missing_auth_ratio=0.04,
        )
        output.append(result.__dict__)
    return output
