"""GraphQL aggregation placeholder."""

SCHEMA_OVERVIEW = {
    'Query': {
        'latestBlock': 'Aggregated latest block view',
        'transaction': 'Transaction details from normalized providers',
        'wallet': 'Wallet-oriented profile and history',
        'assetMetadata': 'Token/NFT metadata lookup',
        'transactionConfirmation': 'Confirmation state and provider attribution',
    },
    'Mutation': {
        'submitTransaction': 'Submit signed transaction and return tracking contract',
    },
}
