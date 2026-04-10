const defaultData01 = {
  id: 'widget-01',
  title: 'Portal Widget 01',
  description: 'Expanded widget scaffold with model and validator.',
  enabled: false,
  tags: ['phase5', 'experiment', 'widget-01'],
  metrics: {
    p50: 101,
    p95: 181,
    errorRate: 0.01,
  },
}

export function widget01Config(overrides = {}) {
  return { ...defaultData01, ...overrides }
}

export function widget01Validate(config) {
  const issues = []
  if (!config.id) issues.push('id is required')
  if (!config.title) issues.push('title is required')
  if (!config.metrics) issues.push('metrics are required')
  if (typeof config.enabled !== 'boolean') issues.push('enabled must be a boolean')
  return { valid: issues.length === 0, issues }
}

export function widget01RenderModel(config = defaultData01) {
  const validation = widget01Validate(config)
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

export function widgetDescribe(config = defaultData01) {
  const model = widget01RenderModel(config)
  return {
    id: config.id,
    title: config.title,
    validation: model.validation,
    metrics: widgetMetricsSummary(config.metrics),
  }
}
