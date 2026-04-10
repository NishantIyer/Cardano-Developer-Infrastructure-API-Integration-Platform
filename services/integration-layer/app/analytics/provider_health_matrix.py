from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ProviderHealthRecord:
    provider: str
    success_rate: float
    p95_latency_ms: float
    sync_lag_seconds: int


def risk_score(record: ProviderHealthRecord) -> float:
    latency_component = min(1.0, record.p95_latency_ms / 1000)
    lag_component = min(1.0, record.sync_lag_seconds / 600)
    reliability_component = 1 - record.success_rate
    return round((latency_component + lag_component + reliability_component) / 3, 4)


def matrix(records: list[ProviderHealthRecord]) -> list[dict]:
    output: list[dict] = []
    for record in records:
        output.append({
            'provider': record.provider,
            'success_rate': record.success_rate,
            'p95_latency_ms': record.p95_latency_ms,
            'sync_lag_seconds': record.sync_lag_seconds,
            'risk_score': risk_score(record),
        })
    return output


def select_primary(records: list[ProviderHealthRecord]) -> str:
    ranked = sorted(records, key=risk_score)
    return ranked[0].provider if ranked else 'none'
