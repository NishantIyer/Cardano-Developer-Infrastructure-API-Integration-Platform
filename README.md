# Cardano Developer Infrastructure API Integration Platform

A modular reference implementation and research platform for Cardano API integration, gateway orchestration, developer portal tooling, infrastructure operations, and optimization research.

## Current Delivery State

- ✅ **Phase 1 completed**: integration/gateway foundations
- ✅ **Phase 2 completed**: developer experience scaffolding
- ✅ **Phase 3 completed (contract-first)**: orchestration and provider contracts
- ✅ **Phase 4 completed (scaffold-first)**: reliability and scale architecture
- 🚧 **Phase 5 in progress**: research, benchmarking, and optimization framework

## Phase 5 Highlights

- Benchmark matrix and datasets for cross-cloud comparisons
- Cost analysis and profiling report templates
- Capacity planning and disaster recovery runbooks
- Research summary contract endpoints in gateway and integration-layer
- Scripted benchmark summary generation from CSV artifacts

## Key Research Artifacts

```text
data/benchmarks/
  provider-comparison.csv
  sync-benchmarks.csv

docs/research/phase-5/
  benchmark-matrix.md
  cost-analysis.md
  profiling-report-template.md

scripts/research/generate_phase5_summary.py
```

## Quick Start

```bash
cd infra/docker
docker compose up --build
```

## Internal Contracts

```bash
curl http://localhost:8080/internal/reliability
curl http://localhost:8080/internal/research-summary
curl http://localhost:8001/internal/research-summary
```

## Planning References

- `docs/phases.md`
- `docs/research/phase-5/benchmark-matrix.md`
- `docs/research/phase-5/cost-analysis.md`
- `docs/operations/capacity-planning-phase-5.md`
