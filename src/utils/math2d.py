from __future__ import annotations

"""Shared maths helpers."""


def clamp(v: float, lo: float, hi: float) -> float:
    """Clamp value v into range [lo, hi]."""
    return max(lo, min(hi, v))
