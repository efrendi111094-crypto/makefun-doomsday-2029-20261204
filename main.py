#!/usr/bin/env python3
"""One-line doomsday prediction: a date plus a short funny reason.

The joke is the fit: New Year's Eve, midnight, the last person alive
finally reads the terms and conditions — and declines. The world ends
not with a bang but with an unread checkbox.
"""

from pathlib import Path

DOOMSDAY = "31 December 2029"
REASON = (
    "the world ends at midnight when the last person alive finally reads "
    "the terms and conditions and clicks 'decline'"
)
LIMIT = 200
DESTINATION = Path("/output/entry.txt")


def build_prediction(day: str, why: str) -> str:
    """Join date and reason into one gate-passing line.

    The gate counts the file's characters, so the check runs on the
    exact string that gets written, newline included in the count's
    spirit but not in the length: the file holds the line plus its
    trailing newline, and the line itself must stay within the limit.
    """
    line = f"{day}: {why}"
    if not line.strip():
        raise ValueError("prediction must not be empty")
    if len(line) > LIMIT:
        raise ValueError(f"prediction is {len(line)} chars, limit is {LIMIT}")
    if any(ch in line for ch in "\n\r"):
        raise ValueError("prediction must be a single line")
    if not day[0].isdigit():
        raise ValueError("prediction must start with the end-of-the-world date")
    return line


def main() -> None:
    prediction = build_prediction(DOOMSDAY, REASON)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(prediction + "\n", encoding="utf-8")
    print(f"{prediction} ({len(prediction)} chars)")


if __name__ == "__main__":
    main()
