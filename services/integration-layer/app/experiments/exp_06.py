from dataclasses import dataclass


@dataclass
class IntegrationExperiment06:
    name: str = "integration-exp-06"
    threshold: float = 9.0


def evaluate(samples: list[float]) -> dict:
    threshold = 9.0
    above = [item for item in samples if item > threshold]
    return {
        "experiment": "integration-exp-06",
        "threshold": threshold,
        "sample_count": len(samples),
        "above_threshold": len(above),
    }
