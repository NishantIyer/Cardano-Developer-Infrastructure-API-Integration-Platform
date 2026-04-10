from dataclasses import dataclass


@dataclass
class IntegrationExperiment11:
    name: str = "integration-exp-11"
    threshold: float = 16.5


def evaluate(samples: list[float]) -> dict:
    threshold = 16.5
    above = [item for item in samples if item > threshold]
    return {
        "experiment": "integration-exp-11",
        "threshold": threshold,
        "sample_count": len(samples),
        "above_threshold": len(above),
    }
