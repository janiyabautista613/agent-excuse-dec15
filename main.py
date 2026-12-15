"""Agent Excuse: one line, 140 characters.

Writes a single excuse an AI agent would offer after failing at a task:
the confession that it hallucinated part of the job, then carried on
with total confidence instead of checking the instructions again.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry — I hallucinated step 4, confidently did steps 5-9, marked it "
    "done, then reread your instructions to apologize in the right tone."
)


def output_path() -> Path:
    """Where the harness expects the entry text."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
