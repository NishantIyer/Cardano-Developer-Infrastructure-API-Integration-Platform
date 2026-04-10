# Cardano Developer Infrastructure Platform — Interview Guide

## 1) One-line Pitch

This project is a **modular reference implementation** for building a Cardano-focused developer platform, combining API integration, gateway orchestration, developer portal UX, infrastructure automation, observability, and research tooling into one coherent engineering codebase.

---

## 2) What Problem It Solves

Cardano developer tooling is often fragmented across multiple data providers, node/indexer interfaces, and custom infrastructure setups. This repository demonstrates how to:

- unify multiple Cardano-facing APIs behind a single gateway
- normalize data contracts in a dedicated integration layer
- provide a developer portal experience for docs, exploration, and SDK examples
- model reliability concerns (cache/rate-limit/telemetry) and production deployment templates
- support research/capacity decisions using benchmark artifacts and scripts

---

## 3) Core Objectives

### Objective A — Unified API Access

Create a stable public interface for developers via an API Gateway so clients do not need to integrate each provider directly.

### Objective B — Provider Abstraction

Centralize provider-specific differences in the Integration Layer with connector and normalization contracts.

### Objective C — Developer Experience

Offer a portal scaffold where teams can document workflows, browse API collections, and view SDK examples.

### Objective D — Reliability Foundations

Demonstrate cache/rate-limit/observability contracts and deployment templates that reflect production concerns.

### Objective E — Research & Optimization

Track cross-cloud benchmarking inputs and provide scripts/templates for cost, performance, and capacity planning.

---

## 4) Architecture Narrative (How to Explain It)

Use this sequence in an interview:

1. **Developer/Client** calls the **API Gateway**.
2. Gateway applies policy controls (auth/rate-limit/cache/telemetry hooks).
3. Gateway delegates Cardano-specific calls to **Integration Layer**.
4. Integration Layer maps requests to provider connectors and normalizes responses.
5. Operational and research surfaces expose internal contracts for diagnostics and planning.
6. **Portal** consumes these APIs/contracts for docs and exploration experiences.

Why this is useful:

- separates external API stability from internal provider churn
- keeps provider logic isolated for easier future integrations
- enables phased implementation from scaffold to production hardening

---

## 5) Repository Walkthrough (What Each Area Does)

## `services/api-gateway`

Public-facing entrypoint service.

Responsibilities:

- health + internal diagnostics endpoints
- request routing/proxying to integration layer
- cache and rate-limit contract handling
- workflow and GraphQL schema contract surfaces
- research + experiments exposure for internal testing

How to describe in interview:

> “The gateway is the policy boundary. It is where we enforce API-level behaviors and provide a stable contract to external consumers.”

## `services/integration-layer`

Backend normalization and orchestration service.

Responsibilities:

- provider connector abstraction and catalog
- normalized responses for blocks/tx/confirmations
- transaction workflow orchestration contract
- provider failover and research-oriented diagnostics
- internal reliability and provider diagnostics endpoints

How to describe:

> “Integration Layer decouples upstream provider details from client-facing contracts. This is where normalization and orchestration semantics live.”

## `portal`

Developer portal scaffold (React/Vite).

Responsibilities:

- docs search UI placeholder
- API explorer and workflow pages
- research snapshot views
- experimental widget configurations

How to describe:

> “Portal is the DX surface where docs, examples, and exploration converge. It is scaffolded to plug into CMS and gateway data contracts.”

## `cms`

Headless CMS modeling and seed content.

Responsibilities:

- content models for docs/tutorials/recipes
- seed content for local demos

## `infra`

Deployment and infrastructure templates.

Responsibilities:

- local docker-compose orchestration
- kubernetes base manifests and HPA scaffolds
- terraform module/environment skeletons

## `observability`

Monitoring/alerting/dashboards scaffolding.

Responsibilities:

- Prometheus scrape targets
- alert rule templates
- Grafana dashboard JSON stubs

## `data/benchmarks` + `scripts`

Research datasets and utility tooling.

Responsibilities:

- benchmark inputs for provider/cost/sync comparisons
- summary generation and local dev scripts
- synthetic tools for iterative experimentation

---

## 6) Key Functional Flows to Explain

## Flow 1 — Latest Block Query

1. Client calls gateway latest-block endpoint.
2. Gateway applies rate-limit/cache behavior.
3. Gateway fetches from integration-layer normalized endpoint.
4. Integration-layer returns normalized payload from provider abstraction.

Interview angle: demonstrates layered API design + extensibility.

## Flow 2 — Transaction Submission Blueprint

1. Client initiates submission through gateway.
2. Auth/policy checks occur at gateway.
3. Integration layer builds submission plan and delegates to submission provider contract.
4. Confirmation contract can be queried separately.

Interview angle: demonstrates orchestration and separation of policy vs provider concerns.

## Flow 3 — Reliability and Diagnostics

1. Internal reliability endpoints expose cache/rate-limit/telemetry contract state.
2. Provider diagnostics expose failover and health-plan structures.
3. Observability files define scrape/alert/dashboard scaffolding.

Interview angle: operational maturity and production-readiness mindset.

## Flow 4 — Research/Optimization Loop

1. Benchmark CSVs are tracked in-repo.
2. Scripts summarize key outcomes.
3. Capacity planning and DR runbooks guide operational decisions.

Interview angle: connects engineering implementation with cost/performance governance.

---

## 7) Phased Delivery Story (How to Explain Evolution)

- **Phase 1:** foundational service scaffolds and basic contracts
- **Phase 2:** developer portal and CMS-oriented DX scaffolding
- **Phase 3:** orchestration/provider/failover contracts
- **Phase 4:** reliability + scale scaffolds (cache/rate-limit/telemetry + infra)
- **Phase 5:** research/optimization artifacts (benchmarks, scripts, runbooks)

Use this in interviews to show structured roadmap thinking instead of one-off coding.

---

## 8) Design Principles You Can Say Out Loud

- modular boundaries over monolith coupling
- contract-first development for iterative integration
- separation of external interface and provider internals
- operational visibility as a first-class requirement
- research-informed infrastructure decisions

---

## 9) What Is Real vs What Is Scaffolded

Be explicit and confident:

**Implemented as scaffold/contract:**

- endpoint structures
- provider abstraction points
- portal component surfaces
- observability and infra templates
- benchmarking/capacity planning artifacts

**Deferred for full production maturity:**

- real provider credentials and robust retries
- persistent distributed cache/rate-limit backing stores
- complete OpenTelemetry pipeline wiring
- hardened security/compliance controls
- validated benchmark runs from live infrastructure

This honesty reads as senior judgment in interviews.

---

## 10) Example Interview Answers

## “What is this project?”

This is a reference architecture and implementation scaffold for Cardano developer infrastructure, combining API gateway, provider integration, DX portal, observability, infra templates, and research tooling.

## “Why split gateway and integration layer?”

The split protects client contracts from provider changes. Gateway handles policy/security/client concerns, while integration-layer handles provider-specific normalization and orchestration.

## “How do you handle scaling/reliability?”

The project introduces Phase-4 reliability contracts: cache abstraction, durable rate-limit design stubs, observability rules, Kubernetes + Terraform templates, and internal diagnostics endpoints.

## “How do you make infra decisions?”

Phase-5 research artifacts define benchmark matrices, cost analysis, profiling templates, and capacity/DR runbooks so decisions are evidence-backed.

## “What would you build next?”

Wire real providers, persistent stores, production telemetry exporters, stronger auth flows, and execute real benchmark experiments to replace synthetic placeholders.

---

## 11) Quick 60-Second Interview Summary Script

> “This project is a modular Cardano developer platform scaffold. It separates concerns into a public API gateway and a backend integration layer that normalizes provider behavior. On top, it includes a developer portal scaffold and CMS models for docs and DX workflows. Operationally, it adds reliability and scale templates—cache/rate-limit/observability contracts plus Kubernetes/Terraform artifacts. Finally, it includes Phase-5 research assets (benchmark datasets, summary scripts, capacity and DR runbooks) to support data-driven infrastructure decisions. The code is intentionally contract-first so teams can iterate from scaffold to production without re-architecting.”

---

## 12) Tips for Presenting This Project

- Always begin with the **problem** (fragmented API/provider ecosystem).
- Then explain the **layered solution** (gateway + integration + portal + infra).
- Show you understand **tradeoffs** (scaffold vs production completeness).
- Close with **roadmap clarity** (what is already modeled and what comes next).

---

## 13) If Asked “What Did You Personally Build Here?”

Use this framework:

1. Defined layered service boundaries and contract endpoints.
2. Added integration/provider orchestration scaffolds and diagnostics.
3. Added portal modules for developer UX surfaces.
4. Added reliability and infrastructure templates.
5. Added research datasets/scripts and planning artifacts for optimization.

This answer demonstrates architecture ownership, not only coding.
