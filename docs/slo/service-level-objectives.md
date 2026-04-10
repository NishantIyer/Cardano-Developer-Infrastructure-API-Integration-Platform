# Service Level Objectives (Phase 4)

## API Gateway

- Availability: 99.9%
- P95 latency: < 250ms for cached reads
- Error budget window: 30 days

## Integration Layer

- Availability: 99.9%
- P95 latency: < 350ms for normalized provider reads
- Failover recovery target: < 60s

## Alerting Rules (Contract)

- High API error-rate
- Provider failover engaged
- Elevated submission failure ratio
