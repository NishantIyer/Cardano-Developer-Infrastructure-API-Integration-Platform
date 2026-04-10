# Phase 5 Cost Analysis Framework

## Cost Buckets

- Compute (nodes, indexers, API services)
- Storage (chain data, index data, snapshots, backups)
- Networking (ingress/egress, inter-zone traffic)
- Observability (metrics/logging retention)

## Comparison Method

1. Normalize to monthly USD for equivalent topology.
2. Overlay reliability requirements (multi-AZ, backup windows).
3. Compare cost per 1k API requests under representative workloads.

## Decision Inputs

- acceptable sync-time window
- SLO constraints
- data retention policy
