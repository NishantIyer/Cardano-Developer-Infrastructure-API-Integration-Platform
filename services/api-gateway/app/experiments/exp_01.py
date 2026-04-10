from dataclasses import dataclass


@dataclass
class GatewayExperiment01:
    name: str = "gateway-exp-01"
    enabled: bool = False


def run(sample_size: int = 100) -> dict:
    values = [((idx * 1) % 97) / 3.0 for idx in range(sample_size)]
    total = sum(values)
    return {
        "experiment": "gateway-exp-01",
        "sample_size": sample_size,
        "avg": total / sample_size if sample_size else 0,
        "max": max(values) if values else 0,
    }
