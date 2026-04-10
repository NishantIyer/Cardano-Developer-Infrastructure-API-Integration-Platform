const defaultData10 = {
  id: 'widget-10',
  title: 'Portal Widget 10',
  description: 'Expanded widget scaffold with model and validator.',
  enabled: false,
  tags: ['phase5', 'experiment', 'widget-10'],
  metrics: {
    p50: 110,
    p95: 190,
    errorRate: 0.01,
  },
}

export function widget10Config(overrides = {}) {
  return { ...defaultData10, ...overrides }
}

export function widget10Validate(config) {
  const issues = []
  if (!config.id) issues.push('id is required')
  if (!config.title) issues.push('title is required')
  if (!config.metrics) issues.push('metrics are required')
  if (typeof config.enabled !== 'boolean') issues.push('enabled must be a boolean')
  return { valid: issues.length === 0, issues }
}

export function widget10RenderModel(config = defaultData10) {
  const validation = widget10Validate(config)
  return {
    header: `${config.title}${config.enabled ? ' (enabled)' : ' (disabled)'}`,
    description: config.description,
    tags: config.tags,
    metrics: config.metrics,
    validation,
  }
}
