from dataclasses import dataclass


@dataclass
class ProviderHealth:
    provider: str
    healthy: bool
    latency_ms: int


class ProviderFailoverPlanner:
    """Phase 3 failover planner stub.

    Later phases should replace this with real health telemetry + weighted routing.
    """

    def plan(self) -> dict:
        health = [
            ProviderHealth('blockfrost', True, 85),
            ProviderHealth('koios', True, 96),
            ProviderHealth('ogmios', False, 999),
        ]
        active = [entry.provider for entry in health if entry.healthy]
        return {
            'primary': active[0] if active else 'none',
            'fallbacks': active[1:],
            'health': [entry.__dict__ for entry in health],
        }
