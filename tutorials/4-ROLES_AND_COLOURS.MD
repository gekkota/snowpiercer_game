

# Tutorial 4 – Roles and Colours (Beginner Friendly)

In this tutorial you’ll upgrade the train so each carriage has a **role** (power, hydroponics, security, etc.) and you can **see the roles instantly** because each role has its own **colour**.

**Important:** We are starting from your current `src/entities/train.py` exactly as it is right now.
You will edit it step-by-step following this guide.

---

## What you’ll build

After finishing this tutorial:
- Every carriage has a `role` (a string like `"power"`)
- There’s a small `CarriageRole` class that stores information about a role
- A `ROLES` dictionary maps role names → role data
- The `draw()` method chooses a carriage colour based on its role
- `_rebuild()` assigns roles in a predictable way (engine first, then a repeating pattern)

When you run the game you should clearly see different colours across the train.

---

## Why do this?

### 1) It makes your game easier to expand
If roles are *data* (a dictionary), you can later add stats without rewriting loads of `if` statements.

### 2) It’s beginner-friendly
You’ll learn a very common pattern used in games:
- **Entity** (carriage) stores a small label (`role`)
- **Definition** (role data) lives in a central place (`ROLES`)

---

## Step 0 – Open the file we’re editing

Open:

- `src/entities/train.py`

You currently have `_Carriage` already containing:

```python
@dataclass
class _Carriage:
    s: float
    role: str = "generic"
```

That’s perfect — we’ll keep it.

---

## Step 1 – Remove the unused NumPy import

At the top of your file, you currently have:

```python
from numpy import power
```

You are not using NumPy anywhere in this project, and it adds confusion for beginners.

✅ Delete that line.

---

## Step 2 – Create a small “role definition” class

Right under your imports (after `Track`), add this code:

```python
# --- Carriage roles (beginner-friendly) ---
# A "role" is just a label describing what a carriage is for.
# We store a colour per role so the change is obvious on screen.
# Later you can add more stats here (power_output, food_output, crew_capacity, etc.).

@dataclass(frozen=True)
class CarriageRole:
    name: str
    colour: tuple[int, int, int]  # RGB
```

### What this means
- `@dataclass` makes a simple class to hold data
- `frozen=True` means it can’t be changed by accident
- `colour` is an RGB tuple, e.g. `(120, 180, 255)`

---

## Step 3 – Create a ROLES dictionary

Under `CarriageRole`, add:

```python
ROLES: dict[str, CarriageRole] = {
    "engine": CarriageRole("engine", (230, 230, 240)),
    "power": CarriageRole("power", (120, 180, 255)),
    "hydroponics": CarriageRole("hydroponics", (120, 210, 170)),
    "security": CarriageRole("security", (230, 140, 140)),
    "generic": CarriageRole("generic", (140, 150, 170)),
}
```

### What this means
- Keys (like `"power"`) are role names
- Values are `CarriageRole(...)` objects
- You can add new roles later by adding another entry

✅ Run the game now if you want — nothing will look different yet (we haven’t used these roles).

---

## Step 4 – Make `add_carriage()` default to a role

Right now, `add_carriage()` adds a carriage like this:

```python
self._carriages.append(_Carriage(s=tail_s - self._spacing))
```

Change it to:

```python
# New carriages default to "generic" until you choose a role.
self._carriages.append(_Carriage(s=tail_s - self._spacing, role="generic"))
```

This makes behaviour predictable for beginners.

---

## Step 5 – Use role colours in `draw()`

Find these lines inside `draw()`:

```python
is_engine = (i == 0)
size = (38, 18) if is_engine else (30, 16)
colour = (230, 230, 240) if is_engine else (140, 150, 170)
outline = (30, 35, 45)
```

Replace them with:

```python
is_engine = (i == 0)
size = (38, 18) if is_engine else (30, 16)

# Pick colour based on role so you can *see* the difference.
# If someone mistypes a role name, we fall back to "generic".
role_def = ROLES.get(c.role, ROLES["generic"])
colour = role_def.colour

outline = (30, 35, 45)
```

### Why use `ROLES.get(...)`?
If you make a typo like `"hydroponic"` (missing s), your game won’t crash — it will just use `generic`.
That’s a very beginner-friendly approach.

✅ Run the game after this step.

You *still* might not see multiple colours yet — because all carriages might still be assigned `engine/power/hydroponics/security` in a way you don’t expect. We’ll fix role assignment next.

---

## Step 6 – Assign roles in `_rebuild()` in a beginner-friendly way

Your current `_rebuild()` cycles through:

```python
roles = ["engine", "power", "hydroponics", "security"]
self._carriages = [_Carriage(s=0.0, role=roles[i % len(roles)]) for i in range(count)]
```

That works, but it means carriage 0 might be `engine`, then carriage 1 is `power`, etc.
We can make it clearer:
- Carriage 0 is always `engine`
- The rest follow a pattern

Replace your `_rebuild()` body with this:

```python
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
```

✅ Run the game.

Now the train should clearly show different carriage colours.

---

## Step 7 – Quick “I did it” checklist

You’re done when:
- `from numpy import power` is removed
- You have `CarriageRole` and `ROLES`
- `draw()` uses `ROLES.get(c.role, ...)` to choose `colour`
- `_rebuild()` assigns roles (engine first)
- You see multiple coloured carriages on screen

---

## Common beginner mistakes

### “NameError: ROLES is not defined”
You likely placed `ROLES` *below* the `Train` class.
Make sure `CarriageRole` and `ROLES` are defined **above** `_Carriage` / `Train`.

### “I only see one colour”
Make sure `_rebuild()` actually assigns different roles.
Also make sure you *restarted the game* after editing.

### “Tuple[int, int, int]” errors on older Python
If you are on Python < 3.9, use:

```python
from typing import Tuple
colour: Tuple[int, int, int]
```

---

## How to expand this (next steps)

### 1) Add stats to roles
Add fields to `CarriageRole`, e.g.:

```python
@dataclass(frozen=True)
class CarriageRole:
    name: str
    colour: tuple[int, int, int]
    power_output: int = 0
    food_output: int = 0
    defence: int = 0
```

Then update `ROLES` entries.

### 2) Make resources depend on roles
In `game.py` update tick, compute totals from roles:
- sum `power_output` across carriages
- sum `food_output` across carriages

### 3) Let the player change roles
Later you can add a simple keybind:
- press `1` to set nearest carriage to `power`
- press `2` to set to `hydroponics`

### 4) Action tie-in
Security carriages could:
- shoot bullets
- reduce damage from enemies

---

## Finished code reference (for checking)

This is how the **role-related parts** should look when finished.
(Do not paste this blindly — compare to your own file so you understand what changed.)

```python
# --- Carriage roles (beginner-friendly) ---
@dataclass(frozen=True)
class CarriageRole:
    name: str
    colour: tuple[int, int, int]


ROLES: dict[str, CarriageRole] = {
    "engine": CarriageRole("engine", (230, 230, 240)),
    "power": CarriageRole("power", (120, 180, 255)),
    "hydroponics": CarriageRole("hydroponics", (120, 210, 170)),
    "security": CarriageRole("security", (230, 140, 140)),
    "generic": CarriageRole("generic", (140, 150, 170)),
}

...

def add_carriage(self) -> None:
    tail_s = self._carriages[-1].s
    self._carriages.append(_Carriage(s=tail_s - self._spacing, role="generic"))

...

# in draw()
role_def = ROLES.get(c.role, ROLES["generic"])
colour = role_def.colour

...

# in _rebuild()
if count == 1:
    self._carriages = [_Carriage(s=0.0, role="engine")]
else:
    pattern = ["power", "hydroponics", "security", "generic"]
    self._carriages = [_Carriage(s=0.0, role="engine")]
    for i in range(1, count):
        self._carriages.append(_Carriage(s=0.0, role=pattern[(i - 1) % len(pattern)]))

self.update(0.0)
```

---

You’ve now built a clean foundation for both **management** (role stats) and **action** (security/combat roles).

Next tutorial ideas:
- Roles affect resources (power/food)
- Simple UI to show per-role totals
- Spawning enemies at hazard nodes + security carriages shooting