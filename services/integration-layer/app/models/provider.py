from dataclasses import dataclass


@dataclass
class ProviderCapability:
    name: str
    supports_submission: bool
    supports_confirmation_tracking: bool
    supports_metadata_queries: bool


PROVIDER_CAPABILITIES = [
    ProviderCapability('blockfrost', False, True, True),
    ProviderCapability('koios', False, True, True),
    ProviderCapability('ogmios', True, False, False),
    ProviderCapability('kupo', False, True, True),
]
