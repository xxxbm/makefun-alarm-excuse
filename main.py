"""The alarm clock's excuse (<=200 chars). Writes /output/entry.txt."""
from pathlib import Path

LINE = (
    "I did ring -- you slapped snooze like it owed you money, so I "
    "took it personally and retired at 7:03."
)


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
