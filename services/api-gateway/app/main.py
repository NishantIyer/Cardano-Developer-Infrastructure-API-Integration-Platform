import os
import time
from collections import defaultdict, deque
from typing import Deque, Dict

import httpx
from fastapi import Depends, FastAPI, HTTPException, Request
from pydantic import BaseModel

from .cache.backend import InMemoryCacheBackend
from .cache.redis_stub import RedisCacheClientStub
from .contracts.phase3_workflows import PHASE3_WORKFLOWS
from .graphql.schema import SCHEMA_OVERVIEW
from .middleware.auth import require_api_key
from .observability.metrics import metrics
from .rate_limit.store import DurableRateLimitStoreStub
from .research.summary import phase5_gateway_research_contract
from .telemetry.otel import phase4_otel_config

INTEGRATION_BASE_URL = os.getenv('INTEGRATION_BASE_URL', 'http://integration-layer:8000')
RATE_LIMIT_PER_MINUTE = int(os.getenv('RATE_LIMIT_PER_MINUTE', '120'))
CACHE_TTL_SECONDS = int(os.getenv('CACHE_TTL_SECONDS', '10'))
REDIS_URL = os.getenv('REDIS_URL', 'redis://redis:6379/0')

app = FastAPI(title='Cardano API Gateway', version='0.5.0')

_requests: Dict[str, Deque[float]] = defaultdict(deque)
cache_backend = InMemoryCacheBackend()
rate_limit_store = DurableRateLimitStoreStub()
redis_cache_stub = RedisCacheClientStub(redis_url=REDIS_URL)


class SubmitTxRequest(BaseModel):
    wallet_id: str
    signed_cbor: str


def _client_key(request: Request) -> str:
    return request.client.host if request.client else 'unknown'


def _enforce_rate_limit(client_key: str) -> None:
    now = time.time()
    bucket = _requests[client_key]
    while bucket and now - bucket[0] > 60:
        bucket.popleft()

    decision = rate_limit_store.evaluate(client_key, RATE_LIMIT_PER_MINUTE, len(bucket))
    if not decision.allowed:
        metrics.rate_limit_blocks += 1
        raise HTTPException(status_code=429, detail='rate limit exceeded')

    bucket.append(now)


async def _fetch_json(path: str) -> dict:
    cached = cache_backend.get(path, CACHE_TTL_SECONDS)
    if cached is not None:
        metrics.cache_hits += 1
        return cached

    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(f'{INTEGRATION_BASE_URL}{path}')
        response.raise_for_status()
        payload = response.json()

    cache_backend.set(path, payload)
    return payload


@app.get('/health')
async def health() -> dict:
    return {'status': 'ok', 'service': 'api-gateway', 'phase': '5'}


@app.get('/internal/reliability')
async def reliability_status() -> dict:
    redis_status = await redis_cache_stub.ping()
    otel = phase4_otel_config()
    return {
        'phase': '5',
        'cache_backend': 'in-memory-with-redis-contract',
        'rate_limit_store': 'durable-store-contract',
        'redis': redis_status,
        'otel': otel.__dict__,
    }


@app.get('/internal/research-summary')
async def research_summary() -> dict:
    return phase5_gateway_research_contract()


@app.get('/api/v1/blocks/latest')
async def latest_block(request: Request) -> dict:
    metrics.request_count += 1
    _enforce_rate_limit(_client_key(request))
    return await _fetch_json('/v1/blocks/latest')


@app.get('/api/v1/tx/{tx_hash}')
async def tx_details(tx_hash: str, request: Request) -> dict:
    metrics.request_count += 1
    _enforce_rate_limit(_client_key(request))
    return await _fetch_json(f'/v1/tx/{tx_hash}')


@app.get('/api/v1/tx/{tx_hash}/confirmation')
async def tx_confirmation(tx_hash: str, request: Request) -> dict:
    metrics.request_count += 1
    _enforce_rate_limit(_client_key(request))
    return await _fetch_json(f'/v1/tx/{tx_hash}/confirmation')


@app.post('/api/v1/tx/submit')
async def submit_transaction(
    payload: SubmitTxRequest,
    request: Request,
    _: None = Depends(require_api_key),
) -> dict:
    metrics.request_count += 1
    _enforce_rate_limit(_client_key(request))
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.post(
            f'{INTEGRATION_BASE_URL}/v1/tx/submit',
            json=payload.model_dump(),
        )
        response.raise_for_status()
        return response.json()


@app.get('/api/v1/workflows/submit-transaction')
async def submit_transaction_workflow_template() -> dict:
    return {
        'workflow': 'submit-transaction',
        'steps': [
            'wallet-authentication',
            'tx-build',
            'tx-sign',
            'tx-submit',
            'confirmation-monitoring',
        ],
    }


@app.get('/graphql/schema-overview')
async def graphql_schema_overview() -> dict:
    return SCHEMA_OVERVIEW


@app.get('/api/v1/contracts/phase3-workflows')
async def phase3_workflow_contracts() -> dict:
    return PHASE3_WORKFLOWS


@app.get('/internal/experiments')
async def experiment_index() -> dict:
    return {
        'phase': '5',
        'experiments': [f'gateway-exp-{idx:02d}' for idx in range(1, 13)],
    }



def _cache_statistics() -> dict:
    return {
        'entries': len(getattr(cache_backend, '_store', {})),
        'ttl_seconds': CACHE_TTL_SECONDS,
    }


def _rate_limit_statistics() -> dict:
    active_clients = len(_requests)
    total_buckets = sum(len(bucket) for bucket in _requests.values())
    return {
        'active_clients': active_clients,
        'total_bucket_entries': total_buckets,
        'limit_per_minute': RATE_LIMIT_PER_MINUTE,
    }


@app.get('/internal/analytics')
async def analytics_snapshot() -> dict:
    return {
        'phase': '5',
        'metrics': {
            'request_count': metrics.request_count,
            'cache_hits': metrics.cache_hits,
            'rate_limit_blocks': metrics.rate_limit_blocks,
        },
        'cache': _cache_statistics(),
        'rate_limit': _rate_limit_statistics(),
    }
