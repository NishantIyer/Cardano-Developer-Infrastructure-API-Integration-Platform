import React from 'react'

import { phaseTwoApiCollections } from '../lib/apiCollections'

export function ApiExplorer() {
  return (
    <section>
      <h2>Interactive API Explorer</h2>
      <ul>
        {phaseTwoApiCollections.map((item) => (
          <li key={item.name}>
            <strong>{item.name}</strong>: {item.description}
          </li>
        ))}
      </ul>
      <p>Planned: live request runner + auth-aware playground.</p>
    </section>
  )
}
