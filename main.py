"""Entry for the make.fun bounty 'Letter to Your Future Self: One Crypto Lesson'.

Writes one deterministic letter to /output/entry.txt (gate: 1-500 chars).
One moment, one cost, one rule: the night the motorbike-repair money became
$61 at 2:47 a.m. because a stranger in a group chat typed 'last chance'.
"""

import os

ENTRY = (
    "Dear future me,\n\n"
    "Remember 2:47 a.m. in the kitchen, refreshing a chart so the light "
    "wouldn't wake anyone, watching the $340 for the motorbike "
    "repair become $61 because a stranger in a group chat typed 'last "
    "chance.' You weren't investing; you were renting hope by the minute.\n\n"
    "So here is the rule that night bought: if a coin needs you awake at "
    "3 a.m., it doesn't get your money. Sleep first. The chart will still "
    "be there in the morning \u2014 make sure you are too.\n\n"
    "\u2014 Me, who finally closed the app"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 500, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

# Revision (coordinator review, 10 Dec 2026): one dated moment (2:47 a.m.,
# $340 to $61) and one obeyable rule (sleep first). 496/500 chars; kept.
