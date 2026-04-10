import httpx


class HttpClientFactory:
    def __init__(self, timeout_seconds: float = 10.0) -> None:
        self.timeout_seconds = timeout_seconds

    def create(self) -> httpx.AsyncClient:
        return httpx.AsyncClient(timeout=self.timeout_seconds)
