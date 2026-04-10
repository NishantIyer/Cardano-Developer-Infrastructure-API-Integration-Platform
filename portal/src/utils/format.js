export function formatLatency(ms) {
  return `${Number(ms).toFixed(1)}ms`
}

export function formatCurrency(usd) {
  return `$${Number(usd).toLocaleString('en-US')}`
}

export function compactText(value, max = 80) {
  if (!value) return ''
  if (value.length <= max) return value
  return `${value.slice(0, max - 3)}...`
}
