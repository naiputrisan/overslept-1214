"""One-line excuse for oversleeping."""

import os

LINE = (
    "In my dream I got up, showered, and commuted, "
    "so my body marked this morning 'done' and closed the ticket."
)


def validate(line: str) -> None:
    assert line.strip(), "line must not be blank"
    assert "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 120, f"character count {len(line)} outside 1..120"


def main() -> None:
    validate(LINE)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
