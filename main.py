"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes the entry line to /output/entry.txt for the make.fun program/v1
harness. The status update: the five-minute task has grown ambitious
enough to plan five years ahead, and its own agent did not make the cut.
"""

import os

ENTRY = "Day three: my five-minute task has a five-year plan, and I'm not in it."


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
