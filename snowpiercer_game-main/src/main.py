from __future__ import annotations

"""Program entry point.

This file intentionally stays small:
- create the Game
- run it

Keeping startup code separate helps keep gameplay code clean.
"""

import sys
from game import Game


def main() -> int:
    """Create and run the game.

    Returns:
        Exit code (0 = success).
    """
    try:
        game = Game()
        game.run()
        return 0
    except KeyboardInterrupt:
        return 0
    except Exception as exc:
        print(f"[FATAL] Unhandled error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
