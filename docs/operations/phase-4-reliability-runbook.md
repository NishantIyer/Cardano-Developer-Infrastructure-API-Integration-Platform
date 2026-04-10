# Phase 4 Reliability Runbook

## Objectives

- introduce distributed-cache contracts
- define durable rate-limiting strategy
- establish telemetry + alerting baselines

## Incident Priorities

1. Provider failover sustained > 10m
2. API error-rate > 5%
3. P95 latency above SLO threshold

## Operational Checks

- verify `/internal/reliability` on gateway and integration-layer
- verify Prometheus scrape health
- verify alert routing for failover and error spikes
