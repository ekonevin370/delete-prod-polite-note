#!/usr/bin/env python3
"""Write a polite one-line note after accidentally deleting production."""
import os

# A thank-you-card tone for an unforgivable blunder: own it plainly,
# leave the postmortem tidy, and be gracious to whoever arrives next.
ENTRY = (
    "Dear team, pardon me — I wiped production entirely by mistake. "
    "I have timestamped my blunder for the postmortem, watered the "
    "plants, and will hold the door for whoever fires me."
)


def main():
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
