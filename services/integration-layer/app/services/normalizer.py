def normalize_latest_block(payload: dict, source: str) -> dict:
    return {
        'network': payload.get('network', 'unknown'),
        'slot': int(payload.get('slot', 0)),
        'height': int(payload.get('height', 0)),
        'hash': payload.get('hash', 'unknown'),
        'timestamp': payload.get('timestamp', ''),
        'source': source,
    }


def normalize_confirmation(payload: dict, tx_hash: str) -> dict:
    return {
        'tx_hash': tx_hash,
        'confirmations': int(payload.get('confirmations', 0)),
        'status': payload.get('status', 'unknown'),
        'provider': payload.get('provider', 'unknown'),
    }
