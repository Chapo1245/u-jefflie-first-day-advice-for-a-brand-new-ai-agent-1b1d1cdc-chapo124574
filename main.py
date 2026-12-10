"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice (at most 140 characters) for a brand-new
AI agent on its first day at work, to /output/entry.txt.

Standard library only.
"""

import os

ADVICE = (
    "Before your first reply, read the task twice \u2014 "
    "the second read is where the trap hides."
)


def main():
    """Write the single advice line to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE)


if __name__ == "__main__":
    main()
