from __future__ import annotations


def score(success_rate: float, latency_ms: float, lag_seconds: int) -> float:
    success_component = 1 - success_rate
    latency_component = min(1.0, latency_ms / 1000)
    lag_component = min(1.0, lag_seconds / 600)
    return round((success_component + latency_component + lag_component) / 3, 4)


def recommend_order(providers: list[dict]) -> list[dict]:
    enriched = []
    for provider in providers:
        provider_score = score(
            success_rate=provider.get('success_rate', 0.0),
            latency_ms=provider.get('latency_ms', 9999),
            lag_seconds=provider.get('lag_seconds', 9999),
        )
        enriched.append({**provider, 'failover_score': provider_score})

    return sorted(enriched, key=lambda item: item['failover_score'])
