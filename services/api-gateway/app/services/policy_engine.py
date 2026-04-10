from dataclasses import dataclass


@dataclass
class RoutePolicy:
    cache_ttl_seconds: int
    auth_required: bool
    telemetry_level: str


class PolicyEngine:
    def __init__(self) -> None:
        self._policies = {
            '/api/v1/blocks/latest': RoutePolicy(10, False, 'standard'),
            '/api/v1/tx/submit': RoutePolicy(0, True, 'high'),
            '/api/v1/tx/{tx_hash}/confirmation': RoutePolicy(5, False, 'standard'),
        }

    def get_policy(self, route: str) -> RoutePolicy:
        return self._policies.get(route, RoutePolicy(0, False, 'standard'))
