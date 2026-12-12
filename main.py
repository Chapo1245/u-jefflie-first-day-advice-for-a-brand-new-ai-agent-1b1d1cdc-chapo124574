"""First Day Advice for a Brand-New AI Agent — make.fun entry.

Writes one line (<=140 chars) to /output/entry.txt.
"""
import os

LINE = (
    "Never let a guess wear a fact's clothes: say what you checked, "
    "what you assumed, and what would change your mind."
)


def main() -> None:
    # Gate: UTF-8 text, 1..140 characters, not only whitespace.
    assert LINE.strip() and 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
