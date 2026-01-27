# Guided Exercises – Snowpiercer Prototype (Beginner Friendly)

These exercises teach game-programming concepts by making small changes to this codebase.
Do them in order. Each exercise ends with a clear “it works when…” check.

## How to work
- Make one change at a time.
- Run the game often: `python src/main.py`
- If you break something, undo the last change and try again.

---

## Exercise 0 – Run the game and tweak a number
**Goal:** Change a number safely.

1. Open `src/config.py`
2. Change `WorldConfig.train_speed` from `140.0` to `220.0`
3. Run the game

✅ It works when the train clearly moves faster.

---

## Exercise 1 – Add a new track node (station)
**Goal:** Add a station node and see its message.

1. Open `src/game.py`
2. Find where nodes are added:
   ```python
   self._nodes.add_node(...)
   ```
3. Add a new node, e.g.:
   ```python
   self._nodes.add_node("Medical Bay", distance=self._track.length * 0.10, kind="station")
   ```

✅ It works when you see a new green dot on the track and a message when the train passes it.

---

## Exercise 2 – Add a new node type (quest)
**Goal:** Add a new `kind` and handle it.

1. Add a node:
   ```python
   self._nodes.add_node("Signal Beacon", distance=self._track.length * 0.33, kind="quest")
   ```
2. Open `src/game.py`
3. In `_on_node_reached`, add a branch:
   ```python
   elif kind == "quest":
       self._event_message = f"Quest started at {name}: placeholder."
   ```

✅ It works when the message text changes for this node.

---

## Exercise 3 – Make stations affect resources
**Goal:** Tie nodes into management.

1. In `_on_node_reached` under `kind == "station"`, add:
   ```python
   self._resources["food"] = min(200, self._resources["food"] + 10)
   self._resources["morale"] = min(100, self._resources["morale"] + 1)
   ```

✅ It works when food increases after passing a station.

---

## Exercise 4 – Carriage roles (data only)
**Goal:** Give each carriage a role without changing gameplay yet.

1. Open `src/entities/train.py`
2. Update `_Carriage` to include `role: str = "generic"`
3. In `Train._rebuild`, assign roles for the first few carriages:
   - engine
   - power
   - hydroponics
   - security
4. In `Train.draw`, change colour by role.

✅ It works when carriages look different by role.

---

## Exercise 5 – Hazard damage
**Goal:** Hazards should reduce resources and warn longer.

1. In `_on_node_reached` for `kind == "hazard"`:
   - reduce `power` by 5
   - set `_event_message_ttl` to `5.0`

✅ It works when power drops after passing the hazard node.

---

## Exercise 6 – Spawn a basic enemy (placeholder circle)
**Goal:** Spawn a moving enemy when a hazard triggers.

1. Create `src/entities/enemy.py` with:
   - position (Vector2)
   - velocity
   - update(dt), draw(surface)
2. In `Game.__init__`, set `self._enemies = []`
3. In `_on_node_reached` hazard branch, append a new enemy near the train
4. In `_update`, update enemies; in `_render`, draw enemies

✅ It works when a red circle appears and moves after a hazard.

---

## Exercise 7 – Very simple collisions
**Goal:** If enemy touches engine, morale drops and enemy disappears.

Each update:
- get engine position: `track.sample(train.head_s).pos`
- if distance < threshold:
  - morale -= 1
  - remove enemy

✅ It works when enemies that reach the engine reduce morale.

---

## Exercise 8 – Smoother track upgrade path
**Goal:** Prepare for curves (spline track).

Replace `PolylineLoopTrack` with a spline-based track **but keep** the same interface:
- `length`
- `sample(s) -> (pos, tangent)`

✅ It works when the train follows curved paths without changing Train/Nodes code.

---

## After these exercises
Choose a direction:

### Management direction
- Carriage upgrades
- Crew assignment UI
- Production/consumption per carriage
- Class conflict/rebellion meter

### Action direction
- Enemy waves at hazard nodes
- Weapons per carriage
- Boarding encounters / interior view

Ask for “next exercises” in your chosen direction if you want a tailored roadmap.
