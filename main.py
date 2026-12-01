#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes one original horoscope line for a programmer to /output/entry.txt.
Standard library only; deterministic output.
"""

import os

ENTRY = (
    "The stars predict your Friday deploy will pass review, "
    "ship at 4:59pm, and page you before your dinner gets cold."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 159:
        raise ValueError(f"entry must be 1-159 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
