from __future__ import annotations

"""Track abstraction.

Everything that moves on the rails should depend on this interface, not a specific track shape.

A track is:
- a loop with total length
- something you can sample by distance `s` to get position + direction
"""

from dataclasses import dataclass
import pygame


@dataclass(frozen=True)
class TrackSample:
    """Result of sampling the track at distance s."""
    pos: pygame.Vector2
    tangent: pygame.Vector2  # unit vector along increasing s


class Track:
    """Closed loop track parameterised by distance `s` in [0, length)."""

    @property
    def length(self) -> float:  # pragma: no cover
        raise NotImplementedError

    def sample(self, s: float) -> TrackSample:  # pragma: no cover
        raise NotImplementedError

    def draw(self, surface: pygame.Surface) -> None:  # pragma: no cover
        raise NotImplementedError
