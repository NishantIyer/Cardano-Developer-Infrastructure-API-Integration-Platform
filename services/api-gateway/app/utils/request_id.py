import hashlib
import time


def generate_request_id(client_key: str, path: str) -> str:
    raw = f'{client_key}:{path}:{time.time_ns()}'.encode('utf-8')
    return hashlib.sha256(raw).hexdigest()[:16]
