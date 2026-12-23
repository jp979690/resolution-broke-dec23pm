#!/usr/bin/env python3
"""The Resolution I Already Broke: One Funny Line

One funny line confessing the save-money resolution already broken on a gym membership, planners and a last takeaway.
"""
import os

TEXT = "I resolved to save money in January, then bought a gym membership, three planners and a 'last' takeaway to celebrate my discipline."

# Entry cap is 160 characters including the newline.
assert len(TEXT) + 1 <= 160
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-23 pm: ran it; length under cap, takeaway punchline stays.
