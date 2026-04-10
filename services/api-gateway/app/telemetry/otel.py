from dataclasses import dataclass


@dataclass
class OTelConfig:
    service_name: str
    exporter_endpoint: str
    enabled: bool


def phase4_otel_config() -> OTelConfig:
    return OTelConfig(
        service_name='api-gateway',
        exporter_endpoint='http://otel-collector:4317',
        enabled=False,
    )
