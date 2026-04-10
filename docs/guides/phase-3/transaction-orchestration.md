# Phase 3 Transaction Orchestration Guide

## Objective

Model the end-to-end submission flow as explicit service contracts.

## Contract Sequence

1. Resolve wallet context (`/v1/wallets/{wallet_id}/context`)
2. Submit signed transaction (`/api/v1/tx/submit`)
3. Track confirmation (`/api/v1/tx/{tx_hash}/confirmation`)

## Notes

- Current implementation is scaffold-first and provider responses are stubs.
- Later phases should add real provider credentials, retries, and persistence.
