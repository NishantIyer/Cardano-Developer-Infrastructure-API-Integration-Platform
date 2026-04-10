from dataclasses import dataclass


@dataclass
class IntegrationExperiment10:
    name: str = "integration-exp-10"
    threshold: float = 15.0


def evaluate(samples: list[float]) -> dict:
    threshold = 15.0
    above = [item for item in samples if item > threshold]
    return {
        "experiment": "integration-exp-10",
        "threshold": threshold,
        "sample_count": len(samples),
        "above_threshold": len(above),
    }
