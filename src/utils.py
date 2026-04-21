"""Shared utility helpers for Phase 1."""


def clamp(value: float, minimum: float, maximum: float) -> float:
    """Clamp a float value to a closed range."""
    return max(minimum, min(maximum, value))
