"""One punchy excuse for being late to work."""

import os

LINE = (
    "Sorry I'm late — my alarm clock booked annual leave and my snooze "
    "button approved it, cc'ing nobody."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
