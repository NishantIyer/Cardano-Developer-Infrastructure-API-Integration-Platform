from __future__ import annotations

from dataclasses import dataclass


@dataclass
class PipelineSample:
    build_ms: float
    sign_ms: float
    submit_ms: float
    confirm_ms: float


def summarize(samples: list[PipelineSample]) -> dict:
    if not samples:
        return {
            'count': 0,
            'build_avg': 0.0,
            'sign_avg': 0.0,
            'submit_avg': 0.0,
            'confirm_avg': 0.0,
            'end_to_end_avg': 0.0,
        }

    build_avg = sum(s.build_ms for s in samples) / len(samples)
    sign_avg = sum(s.sign_ms for s in samples) / len(samples)
    submit_avg = sum(s.submit_ms for s in samples) / len(samples)
    confirm_avg = sum(s.confirm_ms for s in samples) / len(samples)

    return {
        'count': len(samples),
        'build_avg': round(build_avg, 2),
        'sign_avg': round(sign_avg, 2),
        'submit_avg': round(submit_avg, 2),
        'confirm_avg': round(confirm_avg, 2),
        'end_to_end_avg': round(build_avg + sign_avg + submit_avg + confirm_avg, 2),
    }
