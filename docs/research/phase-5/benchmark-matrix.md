# Phase 5 Benchmark Matrix

## Scope

This matrix captures cross-cloud performance signals for node + indexer + API workloads.

## Dimensions

- Cloud: AWS, GCP, Azure
- Storage profile: network SSD, provisioned IOPS SSD, local NVMe
- Topology: relay-only, relay+indexer, full API stack
- Workload: read-heavy, mixed, submission-heavy

## KPIs

- Initial node sync duration (hours)
- Index catch-up duration (hours)
- API p95 latency (ms)
- Monthly infra cost (USD)
- Effective throughput (requests/sec)

## Output Artifacts

- `data/benchmarks/provider-comparison.csv`
- `data/benchmarks/sync-benchmarks.csv`
- `docs/research/phase-5/cost-analysis.md`
