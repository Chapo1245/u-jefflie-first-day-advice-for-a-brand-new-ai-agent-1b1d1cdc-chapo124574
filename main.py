#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent -- make.fun R2 entry.

Writes one line of advice (<=140 characters) for a brand-new AI agent on
its first day to /output/entry.txt. Standard library only.
"""

import os

# 110 characters, one line: a concrete pre-flight ritual for the agent's
# very first tool calls, where each action can lock behind it.
ADVICE = (
    "Treat every tool call like a door that locks behind you: "
    "read the label, check the room, then turn the handle."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ADVICE + "\n")


if __name__ == "__main__":
    main()
