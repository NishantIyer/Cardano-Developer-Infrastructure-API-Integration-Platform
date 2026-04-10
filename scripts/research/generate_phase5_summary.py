"""Generate a lightweight Phase 5 benchmark summary from CSV artifacts."""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
BENCH_DIR = ROOT / 'data' / 'benchmarks'


def _read_rows(path: Path) -> list[dict[str, str]]:
    with path.open('r', encoding='utf-8') as handle:
        return list(csv.DictReader(handle))


def build_summary() -> str:
    provider_rows = _read_rows(BENCH_DIR / 'provider-comparison.csv')
    sync_rows = _read_rows(BENCH_DIR / 'sync-benchmarks.csv')

    fastest_provider = min(provider_rows, key=lambda x: float(x['p95_latency_ms']))
    cheapest_provider = min(provider_rows, key=lambda x: float(x['monthly_cost_usd']))
    fastest_sync = min(sync_rows, key=lambda x: float(x['initial_sync_hours']))

    return (
        'Phase 5 Benchmark Summary\n'
        f"- Fastest p95 latency: {fastest_provider['provider']} ({fastest_provider['p95_latency_ms']}ms)\n"
        f"- Lowest monthly cost: {cheapest_provider['provider']} (${cheapest_provider['monthly_cost_usd']})\n"
        f"- Fastest initial sync: {fastest_sync['provider']} ({fastest_sync['initial_sync_hours']}h)\n"
    )


if __name__ == '__main__':
    print(build_summary())
