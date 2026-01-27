from __future__ import annotations

"""Heads-up display.

This is intentionally simple: it just draws text.
When you add menus later, consider a dedicated UI layer.
"""

import pygame


class HUD:
    def __init__(self) -> None:
        pygame.font.init()
        self._font = pygame.font.Font(None, 26)
        self._small = pygame.font.Font(None, 20)

    def draw(self, surface: pygame.Surface, paused: bool, carriage_count: int, speed: float, resources: dict, message: str) -> None:
        x, y = 14, 14

        header = "PAUSED" if paused else "RUNNING"
        lines = [
            f"{header}  |  Carriages: {carriage_count}  |  Speed: {speed:.0f} px/s",
            f"Food: {resources.get('food', 0):.0f}  Power: {resources.get('power', 0):.0f}  Heat: {resources.get('heat', 0):.0f}  Morale: {resources.get('morale', 0):.0f}",
            "A: add  R: remove  ←/→: speed  Space: pause  Esc: quit",
        ]

        for i, t in enumerate(lines):
            font = self._font if i == 0 else self._small
            surf = font.render(t, True, (230, 235, 245))
            surface.blit(surf, (x, y))
            y += surf.get_height() + 4

        if message:
            y += 6
            msg = self._font.render(message, True, (255, 230, 160))
            surface.blit(msg, (x, y))
