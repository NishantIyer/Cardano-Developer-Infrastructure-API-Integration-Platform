from dataclasses import dataclass


@dataclass
class IntegrationExperiment01:
    name: str = "integration-exp-01"
    threshold: float = 1.5


def evaluate(samples: list[float]) -> dict:
    threshold = 1.5
    above = [item for item in samples if item > threshold]
    return {
        "experiment": "integration-exp-01",
        "threshold": threshold,
        "sample_count": len(samples),
        "above_threshold": len(above),
    }
