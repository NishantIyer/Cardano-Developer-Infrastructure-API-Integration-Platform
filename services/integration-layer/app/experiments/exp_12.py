from dataclasses import dataclass


@dataclass
class IntegrationExperiment12:
    name: str = "integration-exp-12"
    threshold: float = 18.0


def evaluate(samples: list[float]) -> dict:
    threshold = 18.0
    above = [item for item in samples if item > threshold]
    return {
        "experiment": "integration-exp-12",
        "threshold": threshold,
        "sample_count": len(samples),
        "above_threshold": len(above),
    }
