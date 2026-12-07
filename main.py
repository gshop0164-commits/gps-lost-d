"""GPS one-liner entry: the sightseeing circle.

Writes a single joke line, spoken by a GPS unit to a driver who is
completely lost, to /output/entry.txt.
"""

import os

LINE = "You are now driving in a circle. I have decided to call it sightseeing."


MAX_LEN = 200


def validate(line: str) -> str:
    """The gate allows 1 to 200 characters on a single line; keep it inside."""
    text = line.strip()
    if not (1 <= len(text) <= MAX_LEN):
        raise ValueError("joke line must be 1-200 characters")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("joke line must stay on one line")
    return text


def write_entry(line: str) -> None:
    """Write the validated one-liner to the grader's output file."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(validate(line) + "\n")


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
