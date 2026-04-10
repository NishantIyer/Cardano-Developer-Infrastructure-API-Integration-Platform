from datetime import datetime, timezone
from typing import Any, Dict

from .base import CardanoProvider


class MockCardanoProvider(CardanoProvider):
    async def latest_block(self) -> Dict[str, Any]:
        return {
            "network": "preprod",
            "slot": 98765432,
            "height": 11223344,
            "hash": "mock-block-hash-001",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "source": "mock-provider",
        }

    async def tx_details(self, tx_hash: str) -> Dict[str, Any]:
        return {
            "tx_hash": tx_hash,
            "status": "confirmed",
            "confirmations": 42,
            "block_hash": "mock-block-hash-001",
            "fee_lovelace": 182000,
            "source": "mock-provider",
        }
