const defaultData02 = {
  id: 'widget-02',
  title: 'Portal Widget 02',
  description: 'Expanded widget scaffold with model and validator.',
  enabled: false,
  tags: ['phase5', 'experiment', 'widget-02'],
  metrics: {
    p50: 102,
    p95: 182,
    errorRate: 0.01,
  },
}

export function widget02Config(overrides = {}) {
  return { ...defaultData02, ...overrides }
}

export function widget02Validate(config) {
  const issues = []
  if (!config.id) issues.push('id is required')
  if (!config.title) issues.push('title is required')
  if (!config.metrics) issues.push('metrics are required')
  if (typeof config.enabled !== 'boolean') issues.push('enabled must be a boolean')
  return { valid: issues.length === 0, issues }
}

export function widget02RenderModel(config = defaultData02) {
  const validation = widget02Validate(config)
  return {
    header: `${config.title}${config.enabled ? ' (enabled)' : ' (disabled)'}`,
    description: config.description,
    tags: config.tags,
    metrics: config.metrics,
    validation,
  }
}


export function widgetMetricsSummary(metrics) {
  const p50 = Number(metrics?.p50 ?? 0)
  const p95 = Number(metrics?.p95 ?? 0)
  const errorRate = Number(metrics?.errorRate ?? 0)
  return {
    p50,
    p95,
    errorRate,
    spread: p95 - p50,
    health: errorRate < 0.02 ? 'healthy' : 'warning',
  }
}

export function widgetDescribe(config = defaultData02) {
  const model = widget02RenderModel(config)
  return {
    id: config.id,
    title: config.title,
    validation: model.validation,
    metrics: widgetMetricsSummary(config.metrics),
  }
}
