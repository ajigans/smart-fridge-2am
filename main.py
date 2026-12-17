"""Writes one line: a smart fridge judging the fourth 2 AM door opening."""

import os

LINE = ("Fourth opening at 2 AM and he still just stares at the cheese "
        "like it owes him money — family, come collect your raccoon.")


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one sentence"
    assert 1 <= len(line) <= 180, "the entry must fit the 180-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
