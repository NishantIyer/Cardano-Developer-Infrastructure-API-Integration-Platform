from ..models.contracts import GatewayResponseEnvelope


def build_success(data: dict, request_id: str) -> dict:
    envelope = GatewayResponseEnvelope(
        success=True,
        data=data,
        metadata={'request_id': request_id},
    )
    return {
        'success': envelope.success,
        'data': envelope.data,
        'metadata': envelope.metadata,
    }
