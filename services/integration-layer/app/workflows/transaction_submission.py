WORKFLOW_BLUEPRINT = {
    'name': 'transaction-submission',
    'description': 'Reference orchestration flow for building/signing/submitting transactions.',
    'stages': [
        'resolve-wallet-context',
        'fetch-utxos',
        'build-transaction',
        'sign-transaction',
        'submit-to-network',
        'track-confirmation',
    ],
}
