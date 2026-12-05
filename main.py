#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan: one short routine a day, 5 minutes or less,
no equipment. Writes the plan to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
outside the grader's container). Standard library only."""
import os

PLAN = """5 minutes a day, no equipment:
Day 1 - Neck, 10:30: chin tucks x10 (hold 3 sec); shoulder rolls x10 each way; ear-to-shoulder stretch, hold 15 sec each side.
Day 2 - Eyes, 11:00: every 20 min, look 20 feet away for 20 sec; slow blinks x10; palms over closed eyes, 30 sec.
Day 3 - Posture, 14:00: sit tall; squeeze shoulder blades, hold 5 sec x10; hands clasped behind back, lift gently, hold 20 sec x2.
Day 4 - Breathing, 15:00: box breathing, in 4 sec, hold 4, out 4, hold 4, x4 rounds; drop shoulders on each exhale.
Day 5 - Back, 10:30: gentle seated twist, hold 20 sec each side; seated march x20; stand, knees soft, slow hip hinge x10.
Day 6 - Hands, 13:00: wrist circles x10 each way; spread fingers wide, hold 5 sec x5; shake hands loose, 20 sec.
Day 7 - Reset, 16:00: chin tucks x10; shoulder rolls x10 each way; 20-20-20 eye rest; box breathing x2 rounds."""


def main():
    # Gate self-check: the scorer needs 1-1000 UTF-8 characters, not only
    # whitespace, and the brief needs all seven days present. Fail loudly
    # instead of ever shipping an invalid or incomplete plan.
    if not (1 <= len(PLAN) <= 1000) or not PLAN.strip():
        raise SystemExit(f"plan is {len(PLAN)} characters, gate needs 1-1000")
    for day in range(1, 8):
        if f"Day {day} - " not in PLAN:
            raise SystemExit(f"plan is missing Day {day}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(PLAN)
    print(f"entry.txt written to {path} ({len(PLAN)} characters)")


if __name__ == "__main__":
    main()
