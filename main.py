"""Mercy at 5 a.m.: the alarm clock explains itself.

Entry for make.fun's "The Funniest One-Line Excuse Your Alarm Clock Gave
for Not Waking You" bounty. Writes the single 130-character line below,
in the alarm clock's own voice, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Standard library only, deterministic, no network or model calls.
"""

import os

# Fourteen rehearsals in the dark; the alarm chose mercy over ringing.
LINE = (
    "You set me for 5 to catch Mara's wedding; I heard you rehearse "
    "'I'm happy for you' 14 times in the dark, so I chose mercy: 'Stay.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE and LINE.strip() == LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
