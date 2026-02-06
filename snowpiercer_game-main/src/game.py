from __future__ import annotations

"""Main game loop and system wiring.

This is the 'orchestrator' module:
- creates systems (track, nodes, train, HUD)
- runs the classic game loop:
    input -> update -> draw
"""

import pygame

from config import ScreenConfig, WorldConfig
from world.terrain import Terrain
from world.polyline_track import PolylineLoopTrack
from world.nodes import TrackNodes
from entities.train import Train
from ui.hud import HUD


class Game:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption(ScreenConfig.title)
        self._screen = pygame.display.set_mode((ScreenConfig.width, ScreenConfig.height))
        self._clock = pygame.time.Clock()

        self._paused = False
        self._running = True

        w, h = ScreenConfig.width, ScreenConfig.height
        centre = pygame.Vector2(w // 2, h // 2)

        # Background visuals (currently cosmetic)
        self._terrain = Terrain(centre=centre)

        # Track is a non-circular loop made from straight segments.
        # Key idea: Train/Nodes depend only on the Track interface (length + sample),
        # so you can swap this later for splines/branches.
        self._track = PolylineLoopTrack.rect_loop(
            rect=pygame.Rect(
                WorldConfig.track_margin,
                WorldConfig.track_margin,
                w - 2 * WorldConfig.track_margin,
                h - 2 * WorldConfig.track_margin,
            ),
            thickness=WorldConfig.track_thickness,
        )

        # Nodes are 'event points' measured by distance along the track
        self._nodes = TrackNodes(self._track, radius=WorldConfig.node_radius)
        self._nodes.add_node("Tail Sector", distance=0.0, kind="station")
        self._nodes.add_node("Hydroponics", distance=self._track.length * 0.25, kind="station")
        self._nodes.add_node("First Class", distance=self._track.length * 0.55, kind="station")
        self._nodes.add_node("Maintenance", distance=self._track.length * 0.78, kind="hazard")
        self._nodes.add_node("Medical Bay", distance=self._track.length * 0.10, kind="station")
        self._nodes.add_node("Signal Beacon", distance=self._track.length * 0.33, kind="quest")

        # Train movement is distance-based: speed is px/s along the track.
        self._train = Train(
            track=self._track,
            carriage_count=WorldConfig.initial_carriages,
            carriage_spacing=WorldConfig.carriage_spacing,
            speed=WorldConfig.train_speed,
        )

        self._hud = HUD()

        # --- Management placeholders ---
        # Keep these simple while prototyping.
        self._resources = {"food": 120, "power": 85, "heat": 90, "morale": 65}

        # HUD message shown when nodes trigger
        self._event_message = ""
        self._event_message_ttl = 0.0

    def run(self) -> None:
        while self._running:
            dt = self._clock.tick(ScreenConfig.fps) / 1000.0
            self._handle_events()
            if not self._paused:
                self._update(dt)
            self._render()

        pygame.quit()

    def _handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._running = False
                return

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self._running = False
                    return
                if event.key == pygame.K_SPACE:
                    self._paused = not self._paused
                if event.key == pygame.K_a:
                    self._train.add_carriage()
                if event.key == pygame.K_r:
                    self._train.remove_carriage()

        # Continuous keys (held down)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self._train.adjust_speed(-WorldConfig.speed_step, WorldConfig.min_speed, WorldConfig.max_speed)
        if keys[pygame.K_RIGHT]:
            self._train.adjust_speed(WorldConfig.speed_step, WorldConfig.min_speed, WorldConfig.max_speed)

    def _update(self, dt: float) -> None:
        # Movement
        self._train.update(dt)

        # Node triggers
        passed = self._nodes.consume_passed_nodes(
            prev_s=self._train.prev_head_s,
            curr_s=self._train.head_s,
            direction=self._train.direction,
        )
        for node in passed:
            self._on_node_reached(node.name, node.kind)

        # Message TTL
        if self._event_message_ttl > 0:
            self._event_message_ttl = max(0.0, self._event_message_ttl - dt)
            if self._event_message_ttl == 0.0:
                self._event_message = ""

        # Management placeholder: food drain scales with train size
        self._resources["food"] = max(0, self._resources["food"] - dt * (0.05 * self._train.carriage_count))

        # Action placeholder: enemies/hazards/projectiles/collisions go here

    def _on_node_reached(self, name: str, kind: str) -> None:
        """Hook called when the engine crosses a node.

        This is one of the best expansion points in the whole project.
        """
        if kind == "station":
            self._event_message = f"Arrived at {name} (station): trade / recruit / story event placeholder."
            self._resources["food"] = min(200, self._resources["food"] + 10)
            self._resources["morale"] = min(100, self._resources["morale"] + 1)
        elif kind == "hazard":
            self._event_message = f"Warning: {name} (hazard): action encounter placeholder!"
            self._resources["morale"] = max(0, self._resources["morale"] - 2)
        elif kind == "quest":
            self._event_message = f"Quest started at {name}: placeholder."
        else:
            self._event_message = f"Reached {name}: event placeholder."

        self._event_message_ttl = 3.0

    def _render(self) -> None:
        self._screen.fill((15, 18, 24))

        # Draw order: background -> gameplay -> UI
        self._terrain.draw(self._screen)
        self._track.draw(self._screen)
        self._nodes.draw(self._screen)
        self._train.draw(self._screen)

        self._hud.draw(
            self._screen,
            paused=self._paused,
            carriage_count=self._train.carriage_count,
            speed=self._train.speed,
            resources=self._resources,
            message=self._event_message,
        )

        pygame.display.flip()
