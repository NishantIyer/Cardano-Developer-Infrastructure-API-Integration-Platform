const defaultData07 = {
  id: 'widget-07',
  title: 'Portal Widget 07',
  description: 'Expanded widget scaffold with model and validator.',
  enabled: false,
  tags: ['phase5', 'experiment', 'widget-07'],
  metrics: {
    p50: 107,
    p95: 187,
    errorRate: 0.01,
  },
}

export function widget07Config(overrides = {}) {
  return { ...defaultData07, ...overrides }
}

export function widget07Validate(config) {
  const issues = []
  if (!config.id) issues.push('id is required')
  if (!config.title) issues.push('title is required')
  if (!config.metrics) issues.push('metrics are required')
  if (typeof config.enabled !== 'boolean') issues.push('enabled must be a boolean')
  return { valid: issues.length === 0, issues }
}

export function widget07RenderModel(config = defaultData07) {
  const validation = widget07Validate(config)
  return {
    header: `${config.title}${config.enabled ? ' (enabled)' : ' (disabled)'}`,
    description: config.description,
    tags: config.tags,
    metrics: config.metrics,
    validation,
  }
}
