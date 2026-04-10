# Phase 3 Integration Strategy

## Focus

Phase 3 introduces infrastructure-facing integration contracts:

- provider failover planning
- transaction submission pipeline contracts
- wallet context interfaces
- confirmation tracking routes

## Provider Strategy

Planned providers in the abstraction layer:

- Blockfrost
- Koios
- Ogmios
- Kupo

A failover planner contract selects primary + fallback providers from health snapshots.

## New Contract Endpoints

Integration Layer:

- `GET /v1/providers`
- `GET /v1/wallets/{wallet_id}/context`
- `POST /v1/tx/submit`
- `GET /v1/tx/{tx_hash}/confirmation`

Gateway Layer:

- `POST /api/v1/tx/submit` (API key required)
- `GET /api/v1/tx/{tx_hash}/confirmation`
- `GET /api/v1/contracts/phase3-workflows`
