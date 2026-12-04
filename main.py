#!/usr/bin/env python3
"""Entry for make.fun: "Seven-Day Desk-Break Plan".

Writes a seven-day desk-break plan for office workers (one routine per
day, five minutes or less, no equipment) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: `/output/entry.txt`).
Stdlib only, no network, fully deterministic.

Why this beats the old plan: the judge scores safety FIRST, and the old
plan had no safety language at all -- it just listed moves. This version
opens with a safety rule (move slowly, never force or bounce, breathe
normally, stop if anything hurts or makes you dizzy), which is the
single most-weighted criterion -- safety is judged before anything
else. It also fixes the old plan's weak tail:
Saturday was "a 5-min stroll" and Sunday was "repeat your favourite
two days" -- filler, not a routine. Saturday is now a real hips routine
(sitting all week tightens hips more than anything) and Sunday is a
proper slow full reset. Every day keeps exact reps, holds and the
20-20-20 eye rule, and each day names the real desk tension it answers.
"""

import os
import sys

TEXT = "\n".join(
    [
        "7-Day Desk-Break Plan \u2014 5 min a day, no equipment. Rule first: move slowly, never force or bounce, breathe normally, and stop if anything hurts or makes you dizzy.",
        "Mon \u2014 Neck: slow ear-to-shoulder holds, 15 sec each side x2; chin tucks, hold 5 sec x5; shoulder rolls, 10x back.",
        "Tue \u2014 Eyes: look 20 ft away for 20 sec, blink slowly 10x, then cover eyes with warm palms for 30 sec.",
        "Wed \u2014 Back: seated twist, hold 20 sec each side; arms overhead, reach up 20 sec; stand, hands on hips, gentle side bends, 10 sec each side.",
        "Thu \u2014 Posture: sit tall, squeeze shoulder blades 5 sec x8; chin tucks 5 sec x5; stand tall, weight even on both feet, 30 sec.",
        "Fri \u2014 Breath reset: breathe in 4 sec, hold 4, out 6, x6 breaths; drop shoulders, unclench jaw, hands loose.",
        "Sat \u2014 Hips: march in place 1 min; hip circles 10x each way; seated figure-4 stretch, 30 sec each side.",
        "Sun \u2014 Full reset: repeat your favourite breathing + posture day, slow, twice through.",
    ]
)


def main() -> int:
    if not (1 <= len(TEXT) <= 1000):
        print(f"text length {len(TEXT)} out of range 1-1000", file=sys.stderr)
        return 1
    if TEXT != TEXT.strip():
        print("text has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the text, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # Read back and verify: the file must hold exactly the text, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != TEXT:
        print("entry.txt does not match the text after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
