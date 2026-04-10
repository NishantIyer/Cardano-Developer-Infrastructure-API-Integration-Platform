from dataclasses import dataclass
from time import time
from typing import Any


@dataclass
class CacheEntry:
    created_at: float
    payload: dict[str, Any]


class InMemoryCacheBackend:
    """Phase 4 cache abstraction.

    Acts as local fallback while Redis-backed cache is wired in later iterations.
    """

    def __init__(self) -> None:
        self._store: dict[str, CacheEntry] = {}

    def get(self, key: str, ttl_seconds: int) -> dict[str, Any] | None:
        entry = self._store.get(key)
        if not entry:
            return None
        if time() - entry.created_at > ttl_seconds:
            self._store.pop(key, None)
            return None
        return entry.payload

    def set(self, key: str, payload: dict[str, Any]) -> None:
        self._store[key] = CacheEntry(created_at=time(), payload=payload)
