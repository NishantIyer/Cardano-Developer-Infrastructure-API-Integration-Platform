from abc import ABC, abstractmethod
from typing import Any, Dict


class CardanoProvider(ABC):
    @abstractmethod
    async def latest_block(self) -> Dict[str, Any]:
        raise NotImplementedError

    @abstractmethod
    async def tx_details(self, tx_hash: str) -> Dict[str, Any]:
        raise NotImplementedError
