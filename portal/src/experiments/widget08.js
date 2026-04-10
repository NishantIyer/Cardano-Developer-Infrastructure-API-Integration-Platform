const defaultData08 = {
  id: 'widget-08',
  title: 'Portal Widget 08',
  description: 'Expanded widget scaffold with model and validator.',
  enabled: false,
  tags: ['phase5', 'experiment', 'widget-08'],
  metrics: {
    p50: 108,
    p95: 188,
    errorRate: 0.01,
  },
}

export function widget08Config(overrides = {}) {
  return { ...defaultData08, ...overrides }
}

export function widget08Validate(config) {
  const issues = []
  if (!config.id) issues.push('id is required')
  if (!config.title) issues.push('title is required')
  if (!config.metrics) issues.push('metrics are required')
  if (typeof config.enabled !== 'boolean') issues.push('enabled must be a boolean')
  return { valid: issues.length === 0, issues }
}

export function widget08RenderModel(config = defaultData08) {
  const validation = widget08Validate(config)
  return {
    header: `${config.title}${config.enabled ? ' (enabled)' : ' (disabled)'}`,
    description: config.description,
    tags: config.tags,
    metrics: config.metrics,
    validation,
  }
}
