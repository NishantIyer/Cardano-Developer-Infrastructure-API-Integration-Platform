from __future__ import annotations

from dataclasses import dataclass


@dataclass
class IncidentSignal:
    error_rate: float
    p95_latency_ms: float
    rate_limit_block_ratio: float
    upstream_failure_ratio: float


def classify(signal: IncidentSignal) -> dict:
    severity = 'info'
    category = 'nominal'

    if signal.upstream_failure_ratio > 0.1:
        severity = 'critical'
        category = 'upstream-instability'
    elif signal.error_rate > 0.05:
        severity = 'high'
        category = 'application-errors'
    elif signal.p95_latency_ms > 500:
        severity = 'high'
        category = 'latency-regression'
    elif signal.rate_limit_block_ratio > 0.2:
        severity = 'medium'
        category = 'traffic-spike'

    return {
        'severity': severity,
        'category': category,
        'actions': recommended_actions(category),
    }


def recommended_actions(category: str) -> list[str]:
    mapping = {
        'upstream-instability': ['activate-failover', 'degrade-noncritical-routes'],
        'application-errors': ['review-error-logs', 'rollback-latest-change'],
        'latency-regression': ['inspect-cache-hit-rates', 'scale-service-replicas'],
        'traffic-spike': ['raise-rate-limits-for-whitelisted-clients', 'enable-cdn-cache'],
        'nominal': ['continue-monitoring'],
    }
    return mapping.get(category, ['continue-monitoring'])
