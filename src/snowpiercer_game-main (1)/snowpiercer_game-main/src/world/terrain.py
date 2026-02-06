from __future__ import annotations

import pygame


class Terrain:
    """
    PLACEHOLDER terrain.

    Later expansion:
    - Procedural snow storms, blizzards, visibility
    - Heat zones, frozen lakes, ruins, tunnels
    - Points of interest that influence combat/management
    """

    def __init__(self, centre: pygame.Vector2) -> None:
        self._centre = centre

    def draw(self, surface: pygame.Surface) -> None:
        w, h = surface.get_size()

        # Subtle snowy overlay
        overlay = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.rect(overlay, (255, 255, 255, 10), (0, 0, w, h))
        surface.blit(overlay, (0, 0))

        # A faint "ice field" circle-ish region (purely cosmetic)
        pygame.draw.circle(surface, (90, 110, 140), (int(self._centre.x), int(self._centre.y)), 180, 2)
        pygame.draw.circle(surface, (60, 70, 90), (int(self._centre.x), int(self._centre.y)), 260, 1)

        # Light speckles
        for i in range(70):
            x = (i * 113) % w
            y = (i * 197) % h
            surface.set_at((x, y), (190, 200, 220))
