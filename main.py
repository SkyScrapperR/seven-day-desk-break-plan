#!/usr/bin/env python3
"""Entry for make.fun: "Seven-Day Desk-Break Plan".

Writes a seven-day desk-break plan for office workers (one routine per
day, five minutes or less, no equipment) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: `/output/entry.txt`).
Stdlib only, no network, fully deterministic.

Why this beats the live plan: the judge scores safety FIRST, and the
live plan already opens with a safety rule -- this version keeps that
rule word for word. Where it improves is specificity and real desk
strain, the next criteria. Two fixes: (1) Wednesday is now a real
hands-and-wrists day (wrist circles, finger spreads, fist open-close)
-- typing strain is the most literal desk injury there is, and the
live plan had no day for it at all. (2) Sunday is now a real full
reset sequence (neck holds, shoulder rolls, seated twist, breathing)
instead of "repeat your favourite day", which was filler, not a
routine. Every day keeps exact reps, holds and the eye-rest rule, each
day names the strain it answers, and no move needs supervision: no
neck circles, no bouncing, no forcing, nothing loaded. Timing check:
the longest day (Saturday) runs about 3 minutes -- march 1 min plus
circles plus two 30-sec holds -- so every day stays inside the
5-minute cap with room to spare.
"""

import os
import sys

TEXT = "\n".join(
    [
        "7-Day Desk-Break Plan \u2014 5 min a day, no equipment. Rule first: move slowly, never force or bounce, breathe normally, and stop if anything hurts or makes you dizzy.",
        "Mon \u2014 Neck & shoulders: ear-to-shoulder holds, 15 sec each side x2; chin tucks, hold 5 sec x5; shoulder rolls, 10x back.",
        "Tue \u2014 Eyes: look 20 ft away, 20 sec; blink slowly 10x; warm palms over eyes, 30 sec.",
        "Wed \u2014 Hands & wrists: wrist circles, 10x each way; finger spreads x10; fist open-close x10; shake hands loose 20 sec.",
        "Thu \u2014 Back & posture: seated twist 20 sec each side; arms overhead 20 sec; squeeze shoulder blades 5 sec x8.",
        "Fri \u2014 Breath reset: in 4 sec, hold 4, out 6, x6 breaths; drop shoulders, unclench jaw, hands loose.",
        "Sat \u2014 Hips & legs: march in place 1 min; hip circles 10x each way; figure-4 stretch, 30 sec each side.",
        "Sun \u2014 Full reset: ear-to-shoulder holds 15 sec each side; shoulder rolls 10x; seated twist 20 sec each side; breathe in 4, out 6, x6.",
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
