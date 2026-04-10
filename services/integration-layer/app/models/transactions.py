from dataclasses import dataclass


@dataclass
class TransactionPlan:
    wallet_id: str
    network: str
    steps: list[str]


@dataclass
class TransactionStatus:
    tx_hash: str
    confirmations: int
    status: str
