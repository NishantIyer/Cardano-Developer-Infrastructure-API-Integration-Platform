export function buildReliabilityModel(input = {}) {
  const availability = Number(input.availability ?? 99.9)
  const p95Latency = Number(input.p95Latency ?? 250)
  const errorRate = Number(input.errorRate ?? 0.01)

  return {
    availability,
    p95Latency,
    errorRate,
    status: deriveStatus({ availability, p95Latency, errorRate }),
    recommendations: deriveRecommendations({ availability, p95Latency, errorRate }),
  }
}

function deriveStatus({ availability, p95Latency, errorRate }) {
  if (availability < 99.0 || errorRate > 0.05) return 'critical'
  if (p95Latency > 400 || errorRate > 0.02) return 'warning'
  return 'healthy'
}

function deriveRecommendations({ availability, p95Latency, errorRate }) {
  const actions = []
  if (availability < 99.5) actions.push('increase redundancy and failover validation cadence')
  if (p95Latency > 300) actions.push('increase cache hit ratio and profile upstream latency')
  if (errorRate > 0.02) actions.push('audit error classes and apply targeted retries')
  if (actions.length === 0) actions.push('maintain current SLO posture and continue monitoring')
  return actions
}
