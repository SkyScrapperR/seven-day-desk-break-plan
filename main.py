#!/usr/bin/env python3
"""Entry for make.fun: "Seven-Day Desk-Break Plan".

Writes a seven-day desk-break plan for office workers (one routine per
day, five minutes or less, no equipment) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.

Why this plan: each day covers one desk-strain zone (neck, eyes, back,
posture, breathing) with exact moves, hold times and a time of day; every
move is gentle and desk-safe (slow neck turns, never full rolls); Sunday
repeats the two days that helped most, so the plan fits a real week.
"""

import os
import sys

PLAN = "\n".join(
    [
        "7-Day Desk-Break Plan \u2014 5 min a day, no equipment.",
        "Mon 10:00 \u2014 Neck & shoulders: slow neck turns side to side "
        "10x, ear-to-shoulder stretch hold 15 sec each side, shoulder "
        "rolls 10x back.",
        "Tue 11:00 \u2014 Eyes: look at something 20 ft away for 20 sec, "
        "blink slowly 10x, palm your eyes 30 sec.",
        "Wed 13:00 \u2014 Back: seated twist hold 20 sec each side, arms "
        "overhead stretch 20 sec, stand, hands on hips, gentle side "
        "bends 10 sec each side.",
        "Thu 14:00 \u2014 Posture: sit tall, squeeze shoulder blades "
        "5 sec x8, chin tucks hold 5 sec x5, stand tall 30 sec.",
        "Fri 15:00 \u2014 Breathing reset: breathe in 4 sec, hold 4, out "
        "6, x6 breaths, shoulders down, jaw unclenched.",
        "Sat \u2014 Walk: 5-min stroll, arms swinging, look far away "
        "every minute.",
        "Sun \u2014 Full reset: repeat your favourite two days, slow and "
        "easy.",
    ]
)


def main() -> int:
    if not (1 <= len(PLAN) <= 1000):
        print(f"plan length {len(PLAN)} out of range 1-1000", file=sys.stderr)
        return 1
    if PLAN != PLAN.strip():
        print("plan has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the plan, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PLAN)
    # Read back and verify: the file must hold exactly the plan, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != PLAN:
        print("entry.txt does not match the plan after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
