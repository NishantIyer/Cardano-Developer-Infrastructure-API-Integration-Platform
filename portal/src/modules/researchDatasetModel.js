export function buildDatasetOverview(rows = []) {
  const costs = rows.map((item) => Number(item.monthly_cost_usd || 0))
  const p95 = rows.map((item) => Number(item.p95_latency_ms || 0))

  return {
    providers: rows.length,
    minCost: costs.length ? Math.min(...costs) : 0,
    maxCost: costs.length ? Math.max(...costs) : 0,
    minP95: p95.length ? Math.min(...p95) : 0,
    maxP95: p95.length ? Math.max(...p95) : 0,
    bestCostProvider: selectBestCost(rows),
    bestLatencyProvider: selectBestLatency(rows),
  }
}

function selectBestCost(rows) {
  if (!rows.length) return null
  return [...rows].sort((a, b) => Number(a.monthly_cost_usd) - Number(b.monthly_cost_usd))[0]
}

function selectBestLatency(rows) {
  if (!rows.length) return null
  return [...rows].sort((a, b) => Number(a.p95_latency_ms) - Number(b.p95_latency_ms))[0]
}
