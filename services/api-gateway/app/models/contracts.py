from dataclasses import dataclass, field
from typing import Any


@dataclass
class GatewayRequestContext:
    client_key: str
    request_path: str
    request_id: str
    tags: list[str] = field(default_factory=list)


@dataclass
class GatewayResponseEnvelope:
    success: bool
    data: dict[str, Any]
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class GatewayErrorEnvelope:
    code: str
    message: str
    details: dict[str, Any] = field(default_factory=dict)
