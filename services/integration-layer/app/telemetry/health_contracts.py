def phase4_operational_contract() -> dict:
    return {
        'slo_targets': {
            'availability': '99.9%',
            'p95_latency_ms': 350,
        },
        'alerts': ['high-error-rate', 'sync-lag', 'provider-failover-engaged'],
        'dashboards': ['gateway-overview', 'integration-overview', 'tx-submission-pipeline'],
    }
