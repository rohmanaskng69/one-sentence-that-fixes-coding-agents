#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents -- make.fun entry.

Writes a single system-prompt line (122 characters) to /output/entry.txt. The line targets
the most common coding-agent failure mode: declaring a task done without
ever proving it. It is deterministic, uses only the standard library, and
needs no network, clock, or randomness -- two runs give byte-identical
output.
"""

import os

# The entry: one sentence, under 200 characters, paste-ready in a system
# prompt or CLAUDE.md unchanged. It forbids "done" until the tests pass,
# forces a failing test's output into the open, and makes anything the
# agent could not verify explicit instead of silently skipped.
ENTRY = (
    "Do not say done until the tests pass in this repo; "
    "if one fails, paste its output, and name anything "
    "you could not verify."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
