# System Architecture

## Layered Model

1. Infrastructure Layer
2. Data & Indexing Layer
3. Integration Layer
4. API Gateway Layer
5. Developer Portal Layer
6. Documentation & Content Layer

## Request Path

```text
Cardano Node / Indexers / Provider APIs
        ↓
Integration Layer (normalization + provider abstraction)
        ↓
API Gateway (auth, rate limits, cache, policy)
        ↓
Developer Portal / External Clients
```

## Module Responsibilities

### Integration Layer

- Encapsulate provider differences
- Normalize schemas for internal consumers
- Handle provider-level error translation

### API Gateway

- Expose stable public contract
- Enforce auth/rate limiting/policy checks
- Aggregate and shape responses for clients

### Portal + CMS

- Render docs and guides
- Provide interactive API experiences
- Support non-engineering content contributions
