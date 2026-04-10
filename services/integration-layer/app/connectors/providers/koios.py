class KoiosConnector:
    """Phase-1 connector stub for Koios integration."""

    provider_name = 'koios'

    async def fetch_latest_block(self) -> dict:
        return {'provider': self.provider_name, 'status': 'stub'}
