from __future__ import annotations

"""Configuration values (tuning knobs).

If a value is likely to change during development, put it here.
This avoids 'magic numbers' scattered across the codebase.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ScreenConfig:
    """Window/framerate settings."""
    width: int = 1200
    height: int = 760
    fps: int = 60
    title: str = "Snowpiercer – Action + Management Prototype"


@dataclass(frozen=True)
class WorldConfig:
    """Gameplay/world constants."""

    # Track geometry
    track_margin: int = 120
    track_thickness: int = 10

    # Node visuals
    node_radius: int = 7

    # Train setup
    initial_carriages: int = 7
    carriage_spacing: float = 26.0  # pixels along track between carriage centres
    train_speed: float = 140.0      # pixels per second along track

    # Speed tuning (left/right keys)
    speed_step: float = 20.0
    min_speed: float = -320.0
    max_speed: float = 320.0
