"""Validate expected gateway/integration contract route inventory."""

from __future__ import annotations

import json


EXPECTED = {
    'gateway': {
        '/health',
        '/internal/reliability',
        '/internal/research-summary',
        '/internal/analytics',
        '/internal/experiments',
    },
    'integration': {
        '/health',
        '/internal/reliability',
        '/internal/research-summary',
        '/internal/provider-diagnostics',
        '/internal/experiments',
    },
}


def validate(available: dict[str, set[str]]) -> dict:
    output = {}
    for domain, required in EXPECTED.items():
        existing = available.get(domain, set())
        output[domain] = {
            'required': len(required),
            'available': len(existing),
            'missing': sorted(required - existing),
            'extra': sorted(existing - required),
            'compliant': required.issubset(existing),
        }
    return output


if __name__ == '__main__':
    sample = {
        'gateway': {'/health', '/internal/reliability', '/internal/research-summary', '/internal/analytics', '/internal/experiments'},
        'integration': {'/health', '/internal/reliability', '/internal/research-summary', '/internal/provider-diagnostics', '/internal/experiments'},
    }
    print(json.dumps(validate(sample), indent=2))
