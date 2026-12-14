"""Alarm-clock entry, spoken by the clock itself.

The joke needs the clock to sound personally offended: it rang, it
was slapped like a debtor, and it resigned at 7:03. Keeping the
retirement time oddly specific is what makes the excuse feel like a
real grievance rather than a generic gag. One line, under the
200-character limit, written to the harness output path.
"""
from pathlib import Path

CLOCKS_DEFENSE = "I did ring"
OWNERS_CRIME = "you slapped snooze like it owed you money"
RESIGNATION = "so I took it personally and retired at 7:03 sharp."

SPOKEN_LINE = f"{CLOCKS_DEFENSE} -- {OWNERS_CRIME}, {RESIGNATION}"


def ensure_single_line(text: str) -> None:
    assert "\n" not in text, "the clock gets one line, not a speech"
    assert len(text) <= 200, "the clock is concise in its anger"


def deliver(text: str) -> None:
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return
        except OSError:
            continue
    raise RuntimeError("alarm clock could not file its complaint")


if __name__ == "__main__":
    ensure_single_line(SPOKEN_LINE)
    deliver(SPOKEN_LINE)
    print(SPOKEN_LINE)
