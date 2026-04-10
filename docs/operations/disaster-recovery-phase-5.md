# Phase 5 Disaster Recovery Runbook

## Objectives

- restore API availability quickly after regional outage
- maintain reproducible infrastructure state
- preserve chain/index data integrity

## Recovery Steps (Contract)

1. Activate standby infrastructure profile
2. Restore latest snapshots and index state
3. Validate service health endpoints
4. Re-enable traffic gradually
5. Run post-incident benchmark capture
