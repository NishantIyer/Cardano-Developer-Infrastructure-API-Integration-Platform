const defaultData06 = {
  id: 'widget-06',
  title: 'Portal Widget 06',
  description: 'Expanded widget scaffold with model and validator.',
  enabled: false,
  tags: ['phase5', 'experiment', 'widget-06'],
  metrics: {
    p50: 106,
    p95: 186,
    errorRate: 0.01,
  },
}

export function widget06Config(overrides = {}) {
  return { ...defaultData06, ...overrides }
}

export function widget06Validate(config) {
  const issues = []
  if (!config.id) issues.push('id is required')
  if (!config.title) issues.push('title is required')
  if (!config.metrics) issues.push('metrics are required')
  if (typeof config.enabled !== 'boolean') issues.push('enabled must be a boolean')
  return { valid: issues.length === 0, issues }
}

export function widget06RenderModel(config = defaultData06) {
  const validation = widget06Validate(config)
  return {
    header: `${config.title}${config.enabled ? ' (enabled)' : ' (disabled)'}`,
    description: config.description,
    tags: config.tags,
    metrics: config.metrics,
    validation,
  }
}
