from dataclasses import dataclass


@dataclass
class GatewayMetricSnapshot:
    request_count: int = 0
    error_count: int = 0
    cache_hits: int = 0
    rate_limit_blocks: int = 0


metrics = GatewayMetricSnapshot()
