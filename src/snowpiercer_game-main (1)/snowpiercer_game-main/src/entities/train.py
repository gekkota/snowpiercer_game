from __future__ import annotations

"""Train entity (engine + carriages).

Key concept:
- The train is constrained to a Track
- Track positions are parameterised by distance `s`
- Engine has head_s, carriages follow head_s - spacing * index

This avoids physics complexity and makes the system easy to expand.
"""

import math
from dataclasses import dataclass
import pygame
from world.track_base import Track
# --- Carriage roles (beginner-friendly) ---
# A "role" is just a label describing what a carriage is for.
# We store a colour per role so the change is obvious on screen.
# Later you can add more stats here (power_output, food_output, crew_capacity, etc.).

@dataclass(frozen=True)
class CarriageRole:
    name: str
    colour: tuple[int, int, int]  # RGB
ROLES: dict[str, CarriageRole] = {
    "engine": CarriageRole("engine", (230, 230, 240)),
    "power": CarriageRole("power", (120, 180, 255)),
    "hydroponics": CarriageRole("hydroponics", (120, 210, 170)),
    "security": CarriageRole("security", (230, 140, 140)),
    "generic": CarriageRole("generic", (140, 150, 170)),
}

@dataclass
class _Carriage:
    s: float
    role: str = "generic"


class Train:
    def __init__(self, track: Track, carriage_count: int, carriage_spacing: float, speed: float) -> None:
        if carriage_count < 1:
            raise ValueError("carriage_count must be >= 1")
        if carriage_spacing <= 0:
            raise ValueError("carriage_spacing must be > 0")

        self._track = track
        self._spacing = float(carriage_spacing)
        self._speed = float(speed)

        self._head_s = 0.0
        self._prev_head_s = 0.0
        self._carriages: list[_Carriage] = []
        self._rebuild(carriage_count)

    @property
    def carriage_count(self) -> int:
        return len(self._carriages)

    @property
    def speed(self) -> float:
        return self._speed

    @property
    def head_s(self) -> float:
        return self._head_s

    @property
    def prev_head_s(self) -> float:
        return self._prev_head_s

    @property
    def direction(self) -> int:
        return 1 if self._speed >= 0 else -1

    def adjust_speed(self, delta: float, min_speed: float, max_speed: float) -> None:
        self._speed = float(max(min_speed, min(max_speed, self._speed + delta)))

    def add_carriage(self) -> None:
        tail_s = self._carriages[-1].s
        # New carriages default to "generic" until you choose a role.
        self._carriages.append(_Carriage(s=tail_s - self._spacing, role="generic"))

    def remove_carriage(self) -> None:
        if len(self._carriages) <= 1:
            return
        self._carriages.pop()

    def update(self, dt: float) -> None:
        self._prev_head_s = self._head_s
        self._head_s += self._speed * dt
        for i, c in enumerate(self._carriages):
            c.s = self._head_s - i * self._spacing

    def draw(self, surface: pygame.Surface) -> None:
        for i, c in enumerate(self._carriages):
            sample = self._track.sample(c.s)
            pos, tan = sample.pos, sample.tangent
            angle_deg = -math.degrees(math.atan2(tan.y, tan.x))

            is_engine = (i == 0)
            size = (38, 18) if is_engine else (30, 16)

            # Pick colour based on role so you can *see* the difference.
            # If someone mistypes a role name, we fall back to "generic".
            role_def = ROLES.get(c.role, ROLES["generic"])
            colour = role_def.colour

            outline = (30, 35, 45)

            rect_surf = pygame.Surface(size, pygame.SRCALPHA)
            pygame.draw.rect(rect_surf, colour, rect_surf.get_rect(), border_radius=4)
            pygame.draw.rect(rect_surf, outline, rect_surf.get_rect(), width=2, border_radius=4)

            rotated = pygame.transform.rotate(rect_surf, angle_deg)
            r = rotated.get_rect(center=(int(pos.x), int(pos.y)))
            surface.blit(rotated, r.topleft)

        head_pos = self._track.sample(self._head_s).pos
        pygame.draw.circle(surface, (255, 255, 255), (int(head_pos.x), int(head_pos.y)), 3)

    def _rebuild(self, count: int) -> None:
        # Beginner-friendly example:
        # - Carriage 0 is always the engine.
        # - The rest cycle through a few example roles.
        #   You can add your own roles by editing the ROLES dict above.

        if count == 1:
            self._carriages = [_Carriage(s=0.0, role="engine")]
        else:
            pattern = ["power", "hydroponics", "security", "generic"]
            self._carriages = [_Carriage(s=0.0, role="engine")]
            for i in range(1, count):
                self._carriages.append(_Carriage(s=0.0, role=pattern[(i - 1) % len(pattern)]))

        self.update(0.0)
