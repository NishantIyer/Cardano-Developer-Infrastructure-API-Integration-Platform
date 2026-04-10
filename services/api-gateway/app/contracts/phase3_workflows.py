PHASE3_WORKFLOWS = {
    'submit_transaction': {
        'entrypoint': '/api/v1/tx/submit',
        'requires_api_key': True,
        'internal_hops': ['gateway', 'integration-layer', 'provider'],
    },
    'confirmation_tracking': {
        'entrypoint': '/api/v1/tx/{tx_hash}/confirmation',
        'requires_api_key': False,
        'internal_hops': ['gateway', 'integration-layer', 'indexer'],
    },
}
