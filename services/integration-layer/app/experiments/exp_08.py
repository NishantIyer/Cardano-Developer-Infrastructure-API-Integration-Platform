from dataclasses import dataclass


@dataclass
class IntegrationExperiment08:
    name: str = "integration-exp-08"
    threshold: float = 12.0


def evaluate(samples: list[float]) -> dict:
    threshold = 12.0
    above = [item for item in samples if item > threshold]
    return {
        "experiment": "integration-exp-08",
        "threshold": threshold,
        "sample_count": len(samples),
        "above_threshold": len(above),
    }
