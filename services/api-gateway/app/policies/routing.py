ROUTE_POLICIES = {
    '/api/v1/blocks/latest': {'cache_ttl_seconds': 10, 'auth_required': False},
    '/api/v1/tx/{tx_hash}': {'cache_ttl_seconds': 10, 'auth_required': False},
    '/api/v1/submit': {'cache_ttl_seconds': 0, 'auth_required': True},
}
