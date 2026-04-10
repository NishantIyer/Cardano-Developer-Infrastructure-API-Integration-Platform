from dataclasses import dataclass


@dataclass
class GatewayExperiment11:
    name: str = "gateway-exp-11"
    enabled: bool = False


def run(sample_size: int = 100) -> dict:
    values = [((idx * 11) % 97) / 3.0 for idx in range(sample_size)]
    total = sum(values)
    return {
        "experiment": "gateway-exp-11",
        "sample_size": sample_size,
        "avg": total / sample_size if sample_size else 0,
        "max": max(values) if values else 0,
    }
