"""Reconcile benchmark metadata files and emit consistency diagnostics."""

from __future__ import annotations

import csv
import json
from pathlib import Path


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open('r', encoding='utf-8') as handle:
        return list(csv.DictReader(handle))


def reconcile(provider_rows: list[dict], sync_rows: list[dict]) -> dict:
    provider_names = {row['provider'] for row in provider_rows}
    sync_names = {row['provider'] for row in sync_rows}

    return {
        'provider_rows': len(provider_rows),
        'sync_rows': len(sync_rows),
        'only_in_provider': sorted(provider_names - sync_names),
        'only_in_sync': sorted(sync_names - provider_names),
        'consistent': provider_names == sync_names,
    }


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[2]
    provider = load_csv(root / 'data' / 'benchmarks' / 'provider-comparison.csv')
    sync = load_csv(root / 'data' / 'benchmarks' / 'sync-benchmarks.csv')
    print(json.dumps(reconcile(provider, sync), indent=2))
