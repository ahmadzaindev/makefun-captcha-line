"""Funniest CAPTCHA One-Liner — entry picker.

Goal: one line (<=200 chars incl. newline) spoken by a CAPTCHA to
the human proving they are not a robot. Scored on the machine's
polite, suspicious smugness, a first-read twist (a robot would be
finished by now), and tightness; plain instructions lose.
"""

import os

LIMIT = 200

CANDIDATES = [
    "Please select all the traffic lights to prove you are not a robot.",
    "Incorrect. The correct answer was the other bus. Please try again, slowly, the way a human would.",
    "Thank you for proving you are human. Your hesitation on the bicycle has been noted and will be reviewed never.",
    "Select every crosswalk, and take your time: a robot would be finished by now, and I'd hate to be right about you.",
]

SPECIFIC = ["crosswalk", "other bus", "bicycle", "traffic lights"]
TRUE = ["take your time", "right about you", "finished by now"]
BAD = ["prove you are not a robot."]


def score(text):
    # Smug politeness + twist beats a plain instruction.
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in SPECIFIC)
    points += 4 * sum(w in low for w in TRUE)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:  # +1 for the trailing newline in entry.txt
        points -= 1000
    points -= abs(len(text) - 150) // 25
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
