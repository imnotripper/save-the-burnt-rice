#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Save the Burnt Rice — make.fun entry.

Writes exactly three short English steps to rescue the edible
top layer of scorched rice, inside the 1-280 character gate.
Standard library only.
"""

import os
from pathlib import Path

# Winner of an 8-candidate duel (see CANDIDATES.md): no-stir
# keeps charred bits out, bread absorbs smoke without adding
# water (texture stays fluffy), lemon cuts the burnt note.
ENTRY = (
    "1) Don't stir: spoon only the pale top rice into a clean "
    "bowl, leaving every scorched grain behind. 2) Lay a slice "
    "of white bread on top, lid on, 5 minutes to absorb the "
    "smoke. 3) Fluff with a fork, add a squeeze of lemon, and serve."
)
MAX_CHARS = 280


def validate(text: str) -> None:
    """Enforce the gate and exactly three numbered steps."""
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be one trimmed line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate violated: {len(text)} chars")
    for marker in ("1)", "2)", "3)"):
        if text.count(marker) != 1:
            raise ValueError(f"need exactly one {marker} step")
    if "4)" in text:
        raise ValueError("exactly three steps, no fourth")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8").strip() != ENTRY:
        raise RuntimeError("round-trip mismatch")
    print(ENTRY)
    print(f"({len(ENTRY)} chars) -> {target}")


if __name__ == "__main__":
    main()
