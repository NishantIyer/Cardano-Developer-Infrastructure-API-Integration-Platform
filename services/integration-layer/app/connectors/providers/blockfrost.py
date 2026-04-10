class BlockfrostConnector:
    """Phase-1 connector stub for Blockfrost integration."""

    provider_name = 'blockfrost'

    async def fetch_latest_block(self) -> dict:
        return {'provider': self.provider_name, 'status': 'stub'}
