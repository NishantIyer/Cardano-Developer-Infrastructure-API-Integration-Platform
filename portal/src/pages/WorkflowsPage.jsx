import React from 'react'

const workflows = [
  {
    name: 'Submit Transaction',
    steps: ['authenticate', 'build', 'sign', 'submit', 'confirm'],
  },
  {
    name: 'Query Metadata',
    steps: ['resolve-asset', 'fetch-provider-data', 'normalize-response'],
  },
]

export function WorkflowsPage() {
  return (
    <section>
      <h2>Workflow Catalog</h2>
      {workflows.map((workflow) => (
        <article key={workflow.name}>
          <h3>{workflow.name}</h3>
          <ol>
            {workflow.steps.map((step) => (
              <li key={step}>{step}</li>
            ))}
          </ol>
        </article>
      ))}
    </section>
  )
}
