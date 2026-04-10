from dataclasses import dataclass


@dataclass
class IntegrationExperiment09:
    name: str = "integration-exp-09"
    threshold: float = 13.5


def evaluate(samples: list[float]) -> dict:
    threshold = 13.5
    above = [item for item in samples if item > threshold]
    return {
        "experiment": "integration-exp-09",
        "threshold": threshold,
        "sample_count": len(samples),
        "above_threshold": len(above),
    }
