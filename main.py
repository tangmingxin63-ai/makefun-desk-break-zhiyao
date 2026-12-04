"""Seven-Day Desk-Break Plan.

One short plan for office workers: a different five-minute routine
for each of seven days, no equipment, covering neck and shoulders,
eyes, back, posture, wrists and a breathing reset, with exact holds,
counts and timings. The program writes the plan to /output/entry.txt,
where the grader picks it up.
"""

import os

TEXT = """SEVEN-DAY DESK-BREAK PLAN - 5 minutes a day, no equipment, done mid-morning before stiffness sets in.
Day 1, neck and shoulders: ear-to-shoulder tilts, 20 seconds each side, twice; shoulder rolls, 10 forward and 10 back; squeeze shoulder blades together, 5 seconds, 5 times.
Day 2, eyes: look 20 feet away for 20 seconds, 3 times; slow eye circles, 5 each way; palms over closed eyes, rest 1 minute.
Day 3, back: stand, hands on hips, lean gently back 5 seconds, 5 times; side bends, 8 each side; calf raises, 15.
Day 4, posture: chin tucks, 10 holds of 3 seconds; clasp hands behind your back, lift gently, 20 seconds, 3 times; sit tall for 5 slow breaths.
Day 5, wrists: prayer stretch 20 seconds, backs of hands together 20 seconds; spread fingers wide 10 times; wrist circles, 8 each way.
Day 6, breathing: in for 4 counts, hold 4, out for 6 - six rounds, shoulders dropping on each exhale.
Day 7, full loop: 1 minute each of the first move from Days 1-5, then a 1-minute walk."""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
