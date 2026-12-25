"""Alarm: one funny line.

Writes a single line (at most 160 characters) in the alarm clock's own
voice, excusing itself for not waking you, to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Standard library only, deterministic, no network or model calls.
"""

import os

LINE = (
    "You slammed snooze 9 times, so I let you sleep through your "
    "7 a.m. wedding and texted the bride from your phone at 7:04: "
    "'Traffic. Start without me.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip() and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
