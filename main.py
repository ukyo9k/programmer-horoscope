#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes one horoscope line -- the stars' verdict on a Friday deploy --
to /output/entry.txt. Pure standard library.
"""

import pathlib

DESTINATION = pathlib.Path("/output/entry.txt")

# The horoscope, assembled from its three fated beats.
OPENING = "The stars predict your Friday deploy will pass review,"
MIDDLE = "ship at 4:59pm,"
CLOSING = "and page you before your dinner gets cold."


def assemble_horoscope(opening: str, middle: str, closing: str) -> str:
    """Join the three beats into the single horoscope line."""
    return " ".join([opening, middle, closing])


def check_line(line: str) -> str:
    """Guard the line: it must be one non-empty line, no stray newline."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("horoscope line must not be empty")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("horoscope must be a single line")
    if stripped != line:
        raise ValueError("horoscope must have no leading or trailing whitespace")
    if len(stripped) != 113:
        raise ValueError(f"horoscope must be exactly 113 chars, got {len(stripped)}")
    return stripped


def write_entry(path: pathlib.Path, line: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")  # no trailing newline: entry must stay exactly 113 bytes


def main() -> None:
    line = assemble_horoscope(OPENING, MIDDLE, CLOSING)
    line = check_line(line)
    write_entry(DESTINATION, line)


if __name__ == "__main__":
    main()
