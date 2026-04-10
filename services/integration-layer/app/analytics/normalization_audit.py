from __future__ import annotations


def audit_payload(payload: dict, required_fields: list[str]) -> dict:
    missing = [field for field in required_fields if field not in payload]
    unknown = [field for field in payload.keys() if field not in required_fields]

    return {
        'required_fields': required_fields,
        'missing_fields': missing,
        'unknown_fields': unknown,
        'compliant': len(missing) == 0,
    }


def audit_batch(payloads: list[dict], required_fields: list[str]) -> dict:
    results = [audit_payload(payload, required_fields) for payload in payloads]
    compliant = sum(1 for result in results if result['compliant'])
    return {
        'total': len(results),
        'compliant': compliant,
        'non_compliant': len(results) - compliant,
        'results': results,
    }
