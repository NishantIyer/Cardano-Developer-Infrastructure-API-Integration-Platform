# Phase 1 Workflow Contracts

## Query Latest Block

1. Client calls `GET /api/v1/blocks/latest` on gateway
2. Gateway applies request policy and cache lookup
3. Gateway forwards to integration layer `GET /v1/blocks/latest`
4. Integration layer returns normalized payload

## Retrieve Transaction

1. Client calls `GET /api/v1/tx/{tx_hash}`
2. Gateway applies rate limit and forwards upstream
3. Integration layer retrieves provider payload (mock in Phase 1)
4. Gateway returns normalized result

## Submit Transaction (Blueprint)

- Exposed today as a contract template endpoint:
  - `GET /api/v1/workflows/submit-transaction`
  - `GET /v1/workflows/transaction-submission`
- Implementation of signing/submission is deferred to later phases.
