
# Snowpiercer Game – Beginner Documentation

This document explains **how the project works**, **how the code is structured**, and **how you can expand it**.
It is written for someone who is **new to game development and Python**, but curious and willing to experiment.

---

## 1. Big Picture

This game is a **top‑down (bird’s eye) 2D game** inspired by *Snowpiercer*.

Core ideas:
- The **world is frozen**
- A **train loops endlessly** around the map
- Everything important happens **on or around the train**
- The game mixes:
  - **Management** (resources, carriages, population)
  - **Action** (hazards, enemies, events)

The current version is a **playable prototype**, not a finished game.

---

## 2. How the Game Runs (High Level)

When you run:

```bash
python src/main.py
```

This happens:

1. Python starts in `main.py`
2. A `Game` object is created
3. A loop starts:
   - Read player input
   - Update game state
   - Draw everything to the screen
4. This loop runs ~60 times per second

This is called the **game loop**.

---

## 3. Project Folder Structure

```
snowpiercer_game/
│
├── requirements.txt
├── README.md
│
└── src/
    ├── main.py
    ├── game.py
    ├── config.py
    │
    ├── world/
    │   ├── polyline_track.py
    │   ├── nodes.py
    │   ├── terrain.py
    │   └── track_base.py
    │
    ├── entities/
    │   └── train.py
    │
    ├── ui/
    │   └── hud.py
    │
    └── utils/
        └── math2d.py
```

Each folder has **one responsibility**, which makes the code easier to understand and expand.

---

## 4. main.py – Entry Point

Starts the game and exits cleanly.
You usually do not need to change this file.

---

## 5. game.py – The Game Loop

This file:
- Owns the main loop
- Connects all systems together
- Handles input, updates, and rendering

### Update vs Draw
- **Update**: game logic, movement, events
- **Draw**: visuals only

Keep these separate.

---

## 6. config.py – Game Tuning

Stores values you will tweak often:
- Speed
- Spacing
- Counts
- Screen size

Changing these should not break the game.

---

## 7. Track System

The train moves by **distance along the track**, not free movement.

Benefits:
- No derailments
- Easy carriage spacing
- Works with any track shape

### Polyline Track
The current track is a loop of straight segments.
Later you can replace it with curves or branches.

---

## 8. Track Nodes

Nodes are special distances along the track:
- Stations
- Hazards
- Story triggers

They fire when the train passes them.

---

## 9. Train System

The train is a chain of carriages:
- Engine at the front
- Carriages follow at fixed spacing

All movement is deterministic and stable.

---

## 10. HUD

Displays:
- Train state
- Resources
- Messages

Later this can become interactive UI.

---

## 11. Management Expansion Ideas

- Carriage roles
- Crew & passengers
- Class conflict
- Resource chains
- Upgrades

---

## 12. Action Expansion Ideas

- Enemies at hazard nodes
- Turrets on carriages
- Boarding combat
- Environmental hazards

---

## 13. Suggested Learning Path

1. Add a new node
2. Add a new carriage type
3. Add an enemy
4. Add UI interaction
5. Add save/load

---

## 14. Design Philosophy

- Simple systems first
- Clear responsibilities
- Data‑driven design
- Refactor as you learn

---

## 15. Final Notes

This project is designed to be:
- Readable
- Hackable
- Expandable

Break it, experiment, and build your own Snowpiercer.

