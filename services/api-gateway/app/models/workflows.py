from dataclasses import dataclass


@dataclass
class WorkflowStep:
    name: str
    owner: str
    retryable: bool = True


@dataclass
class WorkflowDefinition:
    name: str
    version: str
    steps: list[WorkflowStep]


def default_submission_workflow() -> WorkflowDefinition:
    return WorkflowDefinition(
        name='submit-transaction',
        version='v1',
        steps=[
            WorkflowStep(name='authenticate', owner='gateway', retryable=False),
            WorkflowStep(name='normalize', owner='integration-layer'),
            WorkflowStep(name='submit', owner='provider'),
            WorkflowStep(name='confirm', owner='indexer'),
        ],
    )
