from dataclasses import dataclass


@dataclass
class IntegrationExperiment05:
    name: str = "integration-exp-05"
    threshold: float = 7.5


def evaluate(samples: list[float]) -> dict:
    threshold = 7.5
    above = [item for item in samples if item > threshold]
    return {
        "experiment": "integration-exp-05",
        "threshold": threshold,
        "sample_count": len(samples),
        "above_threshold": len(above),
    }
