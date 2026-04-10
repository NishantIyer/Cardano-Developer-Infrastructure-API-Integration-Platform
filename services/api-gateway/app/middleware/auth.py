from fastapi import Header, HTTPException


def require_api_key(x_api_key: str | None = Header(default=None)) -> None:
    """Phase-1 placeholder auth hook.

    In later phases this will validate JWT/wallet signatures and scopes.
    """
    if x_api_key is None:
        raise HTTPException(status_code=401, detail='missing api key')
