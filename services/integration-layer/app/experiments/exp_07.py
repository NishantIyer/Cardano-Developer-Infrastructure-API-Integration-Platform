from dataclasses import dataclass


@dataclass
class IntegrationExperiment07:
    name: str = "integration-exp-07"
    threshold: float = 10.5


def evaluate(samples: list[float]) -> dict:
    threshold = 10.5
    above = [item for item in samples if item > threshold]
    return {
        "experiment": "integration-exp-07",
        "threshold": threshold,
        "sample_count": len(samples),
        "above_threshold": len(above),
    }
