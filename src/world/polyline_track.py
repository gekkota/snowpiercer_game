from __future__ import annotations

"""Polyline loop track.

A polyline is a chain of straight segments.
We connect the last point back to the first to form a loop.

Upgrade path:
- Start with a polyline (simple)
- Later replace with a spline track while keeping the same Track interface
"""

from dataclasses import dataclass
from typing import List

import pygame

from world.track_base import Track, TrackSample
from utils.math2d import clamp


@dataclass(frozen=True)
class _Segment:
    a: pygame.Vector2
    b: pygame.Vector2
    length: float


class PolylineLoopTrack(Track):
    def __init__(self, points: List[pygame.Vector2], thickness: int = 10) -> None:
        if len(points) < 3:
            raise ValueError("PolylineLoopTrack requires at least 3 points")
        self._points = points
        self._thickness = thickness

        # Precompute segment and cumulative lengths for sampling
        self._segments: List[_Segment] = []
        self._cum_lengths: List[float] = [0.0]

        total = 0.0
        for i in range(len(points)):
            a = points[i]
            b = points[(i + 1) % len(points)]
            seg_len = (b - a).length()
            seg_len = max(seg_len, 1e-6)
            self._segments.append(_Segment(a=a, b=b, length=seg_len))
            total += seg_len
            self._cum_lengths.append(total)

        self._length = total

    @staticmethod
    def rect_loop(rect: pygame.Rect, thickness: int = 10) -> "PolylineLoopTrack":
        pts = [
            pygame.Vector2(rect.left, rect.top),
            pygame.Vector2(rect.right, rect.top),
            pygame.Vector2(rect.right, rect.bottom),
            pygame.Vector2(rect.left, rect.bottom),
        ]
        return PolylineLoopTrack(pts, thickness=thickness)

    @property
    def length(self) -> float:
        return self._length

    def sample(self, s: float) -> TrackSample:
        # Wrap distance
        if self._length <= 0:
            p = self._points[0]
            return TrackSample(pos=p, tangent=pygame.Vector2(1, 0))
        s = s % self._length

        # Find which segment contains s (linear scan is fine for small point counts)
        seg_index = 0
        for i in range(len(self._segments)):
            if self._cum_lengths[i] <= s < self._cum_lengths[i + 1]:
                seg_index = i
                break

        seg = self._segments[seg_index]
        seg_start_s = self._cum_lengths[seg_index]

        # Normalised distance along segment
        t = (s - seg_start_s) / seg.length
        t = clamp(t, 0.0, 1.0)

        pos = seg.a.lerp(seg.b, t)
        d = seg.b - seg.a
        tangent = d.normalize() if d.length_squared() != 0 else pygame.Vector2(1, 0)

        return TrackSample(pos=pos, tangent=tangent)

    def draw(self, surface: pygame.Surface) -> None:
        colour = (170, 175, 190)
        pts = [(int(p.x), int(p.y)) for p in self._points]
        if len(pts) >= 2:
            pygame.draw.lines(surface, colour, True, pts, self._thickness)
