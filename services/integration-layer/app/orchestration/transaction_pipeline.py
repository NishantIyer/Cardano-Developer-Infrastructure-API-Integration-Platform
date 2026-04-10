from dataclasses import dataclass


@dataclass
class TransactionSubmissionRequest:
    wallet_id: str
    unsigned_cbor: str
    signed_cbor: str


def build_submission_plan(wallet_id: str) -> dict:
    return {
        'wallet_id': wallet_id,
        'pipeline': [
            'wallet-context-validation',
            'utxo-resolution',
            'fee-check',
            'submit-to-provider',
            'confirmation-tracking',
        ],
    }
