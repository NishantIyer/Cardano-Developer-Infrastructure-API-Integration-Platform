"""Simple gateway load simulator contract for local testing."""

from __future__ import annotations

import random
import time


def sample_latency() -> float:
    base = random.uniform(50, 200)
    jitter = random.uniform(0, 40)
    return base + jitter


def run(iterations: int = 100) -> dict:
    latencies = []
    for _ in range(iterations):
        latency = sample_latency()
        latencies.append(latency)
        time.sleep(0.001)

    latencies.sort()
    p95_index = int(len(latencies) * 0.95) - 1
    return {
        'iterations': iterations,
        'p50': latencies[len(latencies) // 2],
        'p95': latencies[p95_index],
        'max': max(latencies),
    }


if __name__ == '__main__':
    print(run(250))
