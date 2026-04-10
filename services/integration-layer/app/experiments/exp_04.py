from dataclasses import dataclass


@dataclass
class IntegrationExperiment04:
    name: str = "integration-exp-04"
    threshold: float = 6.0


def evaluate(samples: list[float]) -> dict:
    threshold = 6.0
    above = [item for item in samples if item > threshold]
    return {
        "experiment": "integration-exp-04",
        "threshold": threshold,
        "sample_count": len(samples),
        "above_threshold": len(above),
    }
