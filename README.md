# Snowpiercer (top-down) – action + management starter

A basic, expandable pygame project featuring:
- Bird’s eye view
- Looped (non-circular) track (polyline) that wraps the terrain
- Track nodes (events / stations) along the loop
- Train constrained to the track, with variable carriages

## Setup (venv)
```bash
cd snowpiercer_game
python -m venv .venv

# Linux/macOS
source .venv/bin/activate

# Windows (PowerShell)
# .\.venv\Scripts\Activate.ps1

pip install -r requirements.txt
python src/main.py
```

## Controls
- A: add carriage
- R: remove carriage
- Left/Right: decrease/increase speed
- Space: pause
- Esc: quit

## Notes
This is intentionally a skeleton with placeholders for:
- Management: resources, crew, morale, power/heat, upgrades
- Action: enemies, hazards, shooting/melee, collisions
- World events: nodes, narrative, quests, dynamic track hazards

## Learning path
- Read `SNOWPIERCER_BEGINNER_DOCUMENTATION.md`
- Follow `GUIDED_EXERCISES.md`
