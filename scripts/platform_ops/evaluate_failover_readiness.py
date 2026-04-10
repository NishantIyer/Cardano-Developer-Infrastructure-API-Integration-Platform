"""Evaluate failover readiness scores from provider health snapshots."""

from __future__ import annotations

import json


def score_provider(snapshot: dict) -> float:
    success = float(snapshot.get('success_rate', 0.0))
    latency = float(snapshot.get('latency_ms', 9999))
    lag = float(snapshot.get('lag_seconds', 9999))

    success_penalty = 1 - success
    latency_penalty = min(1.0, latency / 1000)
    lag_penalty = min(1.0, lag / 600)
    return round((success_penalty + latency_penalty + lag_penalty) / 3, 4)


def evaluate(snapshots: list[dict]) -> dict:
    scored = [{**item, 'score': score_provider(item)} for item in snapshots]
    ranked = sorted(scored, key=lambda item: item['score'])
    return {
        'ranked': ranked,
        'primary': ranked[0]['provider'] if ranked else 'none',
        'ready': bool(ranked and ranked[0]['score'] < 0.25),
    }


if __name__ == '__main__':
    sample = [
        {'provider': 'blockfrost', 'success_rate': 0.99, 'latency_ms': 140, 'lag_seconds': 30},
        {'provider': 'koios', 'success_rate': 0.985, 'latency_ms': 180, 'lag_seconds': 50},
        {'provider': 'ogmios', 'success_rate': 0.94, 'latency_ms': 430, 'lag_seconds': 200},
    ]
    print(json.dumps(evaluate(sample), indent=2))
