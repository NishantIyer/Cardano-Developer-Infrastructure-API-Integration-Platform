from typing import TypedDict


class NormalizedLatestBlock(TypedDict):
    network: str
    slot: int
    height: int
    hash: str
    timestamp: str
    source: str
