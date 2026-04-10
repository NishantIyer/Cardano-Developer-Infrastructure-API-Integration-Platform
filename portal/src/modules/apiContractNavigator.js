export const contractRoutes = {
  gateway: [
    '/health',
    '/internal/reliability',
    '/internal/research-summary',
    '/api/v1/blocks/latest',
    '/api/v1/tx/{tx_hash}',
  ],
  integration: [
    '/health',
    '/internal/reliability',
    '/internal/provider-diagnostics',
    '/v1/blocks/latest',
    '/v1/tx/{tx_hash}',
  ],
}

export function listContracts(domain) {
  return contractRoutes[domain] || []
}

export function searchContracts(term) {
  const normalized = String(term || '').toLowerCase()
  return Object.entries(contractRoutes).flatMap(([domain, routes]) =>
    routes
      .filter((route) => route.toLowerCase().includes(normalized))
      .map((route) => ({ domain, route })),
  )
}
