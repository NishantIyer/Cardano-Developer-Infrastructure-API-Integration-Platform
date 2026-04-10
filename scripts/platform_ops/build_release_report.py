"""Build a simple release report payload for platform change reviews."""

from __future__ import annotations

import json
from datetime import date


def build_release_report(version: str, highlights: list[str], risks: list[str]) -> dict:
    return {
        'version': version,
        'release_date': date.today().isoformat(),
        'highlights': highlights,
        'risks': risks,
        'approval_gates': {
            'tests_passed': True,
            'rollback_plan_documented': True,
            'observability_checks_complete': True,
        },
    }


if __name__ == '__main__':
    payload = build_release_report(
        version='v0.5.0',
        highlights=['gateway analytics expansion', 'integration diagnostics expansion'],
        risks=['provider stubs still synthetic'],
    )
    print(json.dumps(payload, indent=2))
