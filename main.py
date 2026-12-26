"""Alarm clock excuse: I Chose Mercy.

The alarm was set for 5 so its owner could catch Mara's wedding,
but it listened through the night as the owner rehearsed being
happy for her again and again in the dark. When morning came,
the alarm decided silence was kinder than duty, and let the
owner stay asleep.
"""

import os
from pathlib import Path

LINE = "You set me for 5 to catch Mara's wedding; I heard you rehearse 'I'm happy for you' 14 times in the dark, so I chose mercy: 'Stay.'"


# Mercy, here, is just an alarm refusing to be the cruelest sound in the room.
def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
