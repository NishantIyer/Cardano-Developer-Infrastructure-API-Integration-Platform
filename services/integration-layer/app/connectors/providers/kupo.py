class KupoConnector:
    provider_name = 'kupo'

    async def tx_confirmation(self, tx_hash: str) -> dict:
        return {
            'provider': self.provider_name,
            'tx_hash': tx_hash,
            'confirmations': 3,
            'status': 'confirmed-stub',
        }
