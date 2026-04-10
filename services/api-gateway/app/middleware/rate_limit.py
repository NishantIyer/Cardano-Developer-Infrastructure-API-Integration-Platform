from dataclasses import dataclass


@dataclass
class RateLimitPolicy:
    burst: int = 30
    per_minute: int = 120


DEFAULT_POLICY = RateLimitPolicy()
