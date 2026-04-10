from dataclasses import dataclass


@dataclass
class IntegrationExperiment02:
    name: str = "integration-exp-02"
    threshold: float = 3.0


def evaluate(samples: list[float]) -> dict:
    threshold = 3.0
    above = [item for item in samples if item > threshold]
    return {
        "experiment": "integration-exp-02",
        "threshold": threshold,
        "sample_count": len(samples),
        "above_threshold": len(above),
    }
