#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note.

Writes one family-friendly, passive-aggressive line (<=180 chars)
to /output/entry.txt, per the make.fun kit gate.
"""
import os

NOTE = (
    "To whoever left two drops in the pot: thank you SO much. Just enough "
    "to claim it wasn't empty, not enough to be coffee. Next time, brew "
    "a pot, not a technicality. :)"
)


def main() -> None:
    assert 1 <= len(NOTE) <= 180, len(NOTE)
    assert "\n" not in NOTE
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
