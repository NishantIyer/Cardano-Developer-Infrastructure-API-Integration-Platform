import React from 'react'

import { formatCurrency, formatLatency } from '../utils/format'

const providerRows = [
  { provider: 'aws', p95: 185, cost: 4200 },
  { provider: 'gcp', p95: 201, cost: 3980 },
  { provider: 'azure', p95: 214, cost: 4095 },
]

export function ResearchPage() {
  return (
    <section>
      <h2>Research Snapshot</h2>
      <table>
        <thead>
          <tr>
            <th>Provider</th>
            <th>P95</th>
            <th>Monthly Cost</th>
          </tr>
        </thead>
        <tbody>
          {providerRows.map((row) => (
            <tr key={row.provider}>
              <td>{row.provider}</td>
              <td>{formatLatency(row.p95)}</td>
              <td>{formatCurrency(row.cost)}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  )
}
