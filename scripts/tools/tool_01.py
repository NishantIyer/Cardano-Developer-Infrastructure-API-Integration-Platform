"""Generated maintenance tool 01."""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class ToolContext:
    tool: str
    version: str
    invoked_at: str


def _build_context() -> ToolContext:
    return ToolContext(
        tool='tool-01',
        version='v1',
        invoked_at=datetime.now(timezone.utc).isoformat(),
    )


def _normalize_payload(payload: dict) -> dict:
    return {
        key: payload[key]
        for key in sorted(payload.keys())
    }


def execute(payload: dict | None = None) -> dict:
    payload = payload or {}
    normalized = _normalize_payload(payload)
    context = _build_context()

    return {
        'tool': context.tool,
        'version': context.version,
        'invoked_at': context.invoked_at,
        'status': 'ok',
        'input_keys': list(normalized.keys()),
        'input_preview': normalized,
        'summary': {
            'item_count': len(normalized),
            'has_seed': 'seed' in normalized,
        },
    }


def to_json(payload: dict | None = None) -> str:
    return json.dumps(execute(payload), indent=2)


if __name__ == '__main__':
    print(to_json({'seed': 1, 'mode': 'auto'}))


def summarize_numbers(values: list[float]) -> dict:
    if not values:
        return {'count': 0, 'min': 0.0, 'max': 0.0, 'avg': 0.0}
    return {
        'count': len(values),
        'min': min(values),
        'max': max(values),
        'avg': sum(values) / len(values),
    }


def dry_run() -> dict:
    payload = {'seed': 1, 'mode': 'dry-run', 'values': [1.0, 2.0, 3.0]}
    result = execute(payload)
    result['numeric_summary'] = summarize_numbers(payload['values'])
    return result
