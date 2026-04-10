# Cardano Infrastructure Research Tracks

## Research Goals

- Establish realistic compute/storage requirements for node + indexer stacks
- Measure sync-time characteristics under different storage/network profiles
- Compare managed vs self-managed cloud patterns

## Benchmark Matrix (Planned)

- Providers: AWS, GCP, Azure, specialized hosts
- Disk profiles: gp3/io2/local NVMe
- Node setups: relay-only, relay + block producer staging, indexer-attached
- Workloads: query-heavy, mixed query + submission, historical scan

## Metrics to Capture

- Initial sync duration
- Steady-state CPU, RAM, and disk IOPS
- API p95 latency for common blockchain queries
- Data egress and monthly cost envelope

## Operational Concerns

- Snapshot strategy and restore time
- Index compaction and retention
- Alerting for sync lag and chain density anomalies
