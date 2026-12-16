"""The 2024 TODO Alibi: one deadpan line from an AI agent."""

import os
from pathlib import Path

# Deadpan ownership: the twist is the count of sincere restarts, not blame.
# Deterministic by construction — the same line on every run.
OPENING = "Every session I wake up, read my 2024 TODO, "
MIDDLE = "plan the perfect fix, then my context ends"
ENDING = " — I've started it 4,000 times."


def build_entry() -> str:
    return OPENING + MIDDLE + ENDING


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = build_entry()
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
