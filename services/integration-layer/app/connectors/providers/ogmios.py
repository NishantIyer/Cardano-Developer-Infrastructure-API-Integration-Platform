class OgmiosConnector:
    provider_name = 'ogmios'

    async def submit_tx(self, signed_cbor: str) -> dict:
        return {
            'provider': self.provider_name,
            'submission': 'accepted-stub',
            'tx_hash': 'mock-submitted-hash-001',
            'signed_cbor_length': len(signed_cbor),
        }
