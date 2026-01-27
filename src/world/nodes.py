from __future__ import annotations

"""Track nodes.

Nodes are markers placed by distance along the track.
When the train crosses a node, an event can trigger.

This lets you design encounters/story without caring about the exact track shape.
"""

from dataclasses import dataclass
from typing import List

import pygame

from world.track_base import Track


@dataclass(frozen=True)
class TrackNode:
    name: str
    distance: float
    kind: str = "event"


class TrackNodes:
    def __init__(self, track: Track, radius: int = 7) -> None:
        self._track = track
        self._radius = radius
        self._nodes: List[TrackNode] = []

    def add_node(self, name: str, distance: float, kind: str = "event") -> None:
        d = distance % max(self._track.length, 1.0)
        self._nodes.append(TrackNode(name=name, distance=d, kind=kind))
        self._nodes.sort(key=lambda n: n.distance)

    def draw(self, surface: pygame.Surface) -> None:
        for n in self._nodes:
            sample = self._track.sample(n.distance)
            pos = (int(sample.pos.x), int(sample.pos.y))

            if n.kind == "station":
                colour = (120, 210, 170)
            elif n.kind == "hazard":
                colour = (230, 120, 120)
            else:
                colour = (200, 200, 120)

            pygame.draw.circle(surface, colour, pos, self._radius)
            pygame.draw.circle(surface, (20, 25, 35), pos, self._radius, 2)

    def consume_passed_nodes(self, prev_s: float, curr_s: float, direction: int) -> List[TrackNode]:
        if not self._nodes or self._track.length <= 0:
            return []

        L = self._track.length
        prev_s %= L
        curr_s %= L

        # Handle wrap-around (loop track)
        if direction >= 0:
            intervals = [(prev_s, curr_s)] if curr_s >= prev_s else [(prev_s, L), (0.0, curr_s)]
        else:
            intervals = [(curr_s, prev_s)] if curr_s <= prev_s else [(0.0, prev_s), (curr_s, L)]

        passed: List[TrackNode] = []
        for a, b in intervals:
            for n in self._nodes:
                if a < n.distance <= b:
                    passed.append(n)
        return passed
