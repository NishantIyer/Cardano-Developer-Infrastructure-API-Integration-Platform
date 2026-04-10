export const workflowCatalog = [
  {
    id: 'submit-transaction',
    name: 'Submit Transaction',
    category: 'transaction',
    stages: ['authenticate', 'build', 'sign', 'submit', 'confirm'],
    complexity: 'high',
  },
  {
    id: 'query-asset-metadata',
    name: 'Query Asset Metadata',
    category: 'query',
    stages: ['resolve-asset', 'select-provider', 'normalize-result'],
    complexity: 'medium',
  },
]

export function findWorkflow(id) {
  return workflowCatalog.find((entry) => entry.id === id) || null
}

export function workflowSummary() {
  return {
    total: workflowCatalog.length,
    highComplexity: workflowCatalog.filter((entry) => entry.complexity === 'high').length,
    categories: [...new Set(workflowCatalog.map((entry) => entry.category))],
  }
}
