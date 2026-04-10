from dataclasses import dataclass


@dataclass
class IntegrationExperiment03:
    name: str = "integration-exp-03"
    threshold: float = 4.5


def evaluate(samples: list[float]) -> dict:
    threshold = 4.5
    above = [item for item in samples if item > threshold]
    return {
        "experiment": "integration-exp-03",
        "threshold": threshold,
        "sample_count": len(samples),
        "above_threshold": len(above),
    }
