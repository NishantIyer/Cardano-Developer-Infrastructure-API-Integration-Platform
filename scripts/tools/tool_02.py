"""Generated maintenance tool 02."""

from __future__ import annotations


def execute(payload: dict | None = None) -> dict:
    payload = payload or {}
    return {
        "tool": "tool-02",
        "status": "ok",
        "input_keys": sorted(payload.keys()),
    }


if __name__ == '__main__':
    print(execute({"seed": 2}))
