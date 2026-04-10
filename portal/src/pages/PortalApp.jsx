import React from 'react'

import { DocSearch } from '../components/DocSearch'
import { ApiExplorer } from '../components/ApiExplorer'
import { SdkExamples } from '../components/SdkExamples'
import { ResearchPage } from './ResearchPage'
import { WorkflowsPage } from './WorkflowsPage'
import { workflowSummary } from '../modules/workflowCatalog'
import { listContracts } from '../modules/apiContractNavigator'

export function PortalApp() {
  const summary = workflowSummary()
  const gatewayContracts = listContracts('gateway')

  return (
    <main style={{ fontFamily: 'sans-serif', padding: '1rem 2rem' }}>
      <h1>Cardano Developer Portal</h1>
      <p>
        Professional DX surface for architecture exploration, workflow cataloging,
        API contract navigation, and research summaries.
      </p>

      <section>
        <h2>Platform Snapshot</h2>
        <ul>
          <li>Total workflows: {summary.total}</li>
          <li>High complexity workflows: {summary.highComplexity}</li>
          <li>Gateway contract count: {gatewayContracts.length}</li>
        </ul>
      </section>

      <DocSearch />
      <ApiExplorer />
      <WorkflowsPage />
      <ResearchPage />
      <SdkExamples />
    </main>
  )
}
