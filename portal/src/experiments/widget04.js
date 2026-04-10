const defaultData04 = {
  id: 'widget-04',
  title: 'Portal Widget 04',
  description: 'Expanded widget scaffold with model and validator.',
  enabled: false,
  tags: ['phase5', 'experiment', 'widget-04'],
  metrics: {
    p50: 104,
    p95: 184,
    errorRate: 0.01,
  },
}

export function widget04Config(overrides = {}) {
  return { ...defaultData04, ...overrides }
}

export function widget04Validate(config) {
  const issues = []
  if (!config.id) issues.push('id is required')
  if (!config.title) issues.push('title is required')
  if (!config.metrics) issues.push('metrics are required')
  if (typeof config.enabled !== 'boolean') issues.push('enabled must be a boolean')
  return { valid: issues.length === 0, issues }
}

export function widget04RenderModel(config = defaultData04) {
  const validation = widget04Validate(config)
  return {
    header: `${config.title}${config.enabled ? ' (enabled)' : ' (disabled)'}`,
    description: config.description,
    tags: config.tags,
    metrics: config.metrics,
    validation,
  }
}
