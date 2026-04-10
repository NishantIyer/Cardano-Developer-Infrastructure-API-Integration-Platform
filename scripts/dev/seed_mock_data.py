"""Utility script to generate extra mock datasets for local experiments."""

from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    out = root / 'data' / 'benchmarks' / 'generated-mock-runs.json'
    runs = [
        {'run_id': f'run-{i:03d}', 'p95_ms': 170 + i, 'cost_usd': 3800 + i * 10}
        for i in range(1, 21)
    ]
    out.write_text(json.dumps(runs, indent=2), encoding='utf-8')
    print(f'wrote {len(runs)} runs to {out}')


if __name__ == '__main__':
    main()
