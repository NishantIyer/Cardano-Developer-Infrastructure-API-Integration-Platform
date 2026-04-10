import React from 'react'

import { DocSearch } from '../components/DocSearch'
import { ApiExplorer } from '../components/ApiExplorer'
import { SdkExamples } from '../components/SdkExamples'
import { ResearchPage } from './ResearchPage'
import { WorkflowsPage } from './WorkflowsPage'

export function PortalApp() {
  return (
    <main style={{ fontFamily: 'sans-serif', padding: '1rem 2rem' }}>
      <h1>Cardano Developer Portal</h1>
      <p>
        Expanded scaffold with workflows and research snapshots to mirror a
        comprehensive internal developer platform.
      </p>
      <DocSearch />
      <ApiExplorer />
      <WorkflowsPage />
      <ResearchPage />
      <SdkExamples />
    </main>
  )
}
