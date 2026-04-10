"""Phase 2 SDK example (Python)."""

import requests


def get_tx_details(tx_hash: str) -> dict:
    response = requests.get(f'http://localhost:8080/api/v1/tx/{tx_hash}', timeout=10)
    response.raise_for_status()
    return response.json()


if __name__ == '__main__':
    print(get_tx_details('demo-tx-123'))
