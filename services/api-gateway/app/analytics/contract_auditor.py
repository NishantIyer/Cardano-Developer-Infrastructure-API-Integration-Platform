from __future__ import annotations


def audit_contract_surface(available_routes: list[str], required_routes: list[str]) -> dict:
    available = set(available_routes)
    required = set(required_routes)
    missing = sorted(required - available)
    extra = sorted(available - required)

    return {
        'required_count': len(required),
        'available_count': len(available),
        'missing_routes': missing,
        'extra_routes': extra,
        'compliant': len(missing) == 0,
    }


def audit_summary(results: list[dict]) -> dict:
    compliant = [entry for entry in results if entry.get('compliant')]
    non_compliant = [entry for entry in results if not entry.get('compliant')]
    return {
        'total_audits': len(results),
        'compliant': len(compliant),
        'non_compliant': len(non_compliant),
    }
