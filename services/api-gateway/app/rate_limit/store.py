from dataclasses import dataclass


@dataclass
class RateLimitDecision:
    allowed: bool
    remaining: int


class DurableRateLimitStoreStub:
    """Phase 4 durable rate-limiting contract.

    Replace with Redis or Postgres-backed token bucket implementation.
    """

    def evaluate(self, key: str, limit: int, used: int) -> RateLimitDecision:
        remaining = max(0, limit - used)
        return RateLimitDecision(allowed=used < limit, remaining=remaining)
