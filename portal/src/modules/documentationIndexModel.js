export function buildDocumentationIndex(documents = []) {
  const map = new Map()

  for (const doc of documents) {
    const key = String(doc.slug || '').trim()
    if (!key) continue
    map.set(key, {
      title: doc.title || key,
      tags: Array.isArray(doc.tags) ? doc.tags : [],
      summary: doc.summary || '',
      updatedAt: doc.updatedAt || null,
    })
  }

  return {
    total: map.size,
    entries: Object.fromEntries(map.entries()),
  }
}

export function searchIndex(index, query) {
  const normalized = String(query || '').toLowerCase()
  const entries = Object.entries(index.entries || {})
  return entries
    .filter(([, doc]) => {
      const haystack = `${doc.title} ${doc.summary} ${(doc.tags || []).join(' ')}`.toLowerCase()
      return haystack.includes(normalized)
    })
    .map(([slug, doc]) => ({ slug, ...doc }))
}
