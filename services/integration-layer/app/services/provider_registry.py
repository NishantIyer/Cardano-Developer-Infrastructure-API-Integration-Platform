from ..models.provider import PROVIDER_CAPABILITIES


class ProviderRegistry:
    def list_capabilities(self) -> list[dict]:
        return [entry.__dict__ for entry in PROVIDER_CAPABILITIES]

    def providers_for_submission(self) -> list[str]:
        return [entry.name for entry in PROVIDER_CAPABILITIES if entry.supports_submission]
