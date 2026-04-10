from fastapi import FastAPI
from pydantic import BaseModel

from .connectors.mock_provider import MockCardanoProvider
from .connectors.providers.kupo import KupoConnector
from .connectors.providers.ogmios import OgmiosConnector
from .orchestration.provider_failover import ProviderFailoverPlanner
from .orchestration.transaction_pipeline import build_submission_plan
from .research.summary import phase5_research_summary
from .telemetry.health_contracts import phase4_operational_contract
from .workflows.transaction_submission import WORKFLOW_BLUEPRINT

app = FastAPI(title='Cardano Integration Layer', version='0.5.0')
provider = MockCardanoProvider()
ogmios = OgmiosConnector()
kupo = KupoConnector()
failover_planner = ProviderFailoverPlanner()


class SubmitTransactionPayload(BaseModel):
    wallet_id: str
    signed_cbor: str


@app.get('/health')
async def health() -> dict:
    return {'status': 'ok', 'service': 'integration-layer', 'phase': '5'}


@app.get('/internal/reliability')
async def reliability_contract() -> dict:
    return phase4_operational_contract()


@app.get('/internal/research-summary')
async def research_summary() -> dict:
    return phase5_research_summary()


@app.get('/v1/blocks/latest')
async def latest_block() -> dict:
    return await provider.latest_block()


@app.get('/v1/tx/{tx_hash}')
async def tx_details(tx_hash: str) -> dict:
    return await provider.tx_details(tx_hash)


@app.get('/v1/providers')
async def providers() -> dict:
    return {
        'active': ['mock-provider'],
        'planned': ['blockfrost', 'koios', 'ogmios', 'kupo'],
        'failover_plan': failover_planner.plan(),
    }


@app.get('/v1/workflows/transaction-submission')
async def transaction_submission_workflow() -> dict:
    return WORKFLOW_BLUEPRINT


@app.get('/v1/wallets/{wallet_id}/context')
async def wallet_context(wallet_id: str) -> dict:
    return {
        'wallet_id': wallet_id,
        'network': 'preprod',
        'auth_mode': 'wallet-signature-planned',
        'capabilities': ['query', 'submit'],
    }


@app.post('/v1/tx/submit')
async def submit_transaction(payload: SubmitTransactionPayload) -> dict:
    submission = await ogmios.submit_tx(payload.signed_cbor)
    return {
        'tx_hash': submission['tx_hash'],
        'submission_status': submission['submission'],
        'provider': submission['provider'],
        'plan': build_submission_plan(payload.wallet_id),
    }


@app.get('/v1/tx/{tx_hash}/confirmation')
async def tx_confirmation(tx_hash: str) -> dict:
    return await kupo.tx_confirmation(tx_hash)


@app.get('/internal/experiments')
async def experiment_index() -> dict:
    return {
        'phase': '5',
        'experiments': [f'integration-exp-{idx:02d}' for idx in range(1, 13)],
    }



def _provider_summary() -> dict:
    plan = failover_planner.plan()
    return {
        'primary': plan.get('primary'),
        'fallback_count': len(plan.get('fallbacks', [])),
        'health_entries': len(plan.get('health', [])),
    }


@app.get('/internal/provider-diagnostics')
async def provider_diagnostics() -> dict:
    return {
        'phase': '5',
        'provider_summary': _provider_summary(),
        'research': phase5_research_summary(),
    }
