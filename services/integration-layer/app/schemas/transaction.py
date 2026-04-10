from typing import TypedDict


class TxSubmitResponse(TypedDict):
    tx_hash: str
    submission_status: str
    provider: str


class TxConfirmationResponse(TypedDict):
    tx_hash: str
    confirmations: int
    status: str
