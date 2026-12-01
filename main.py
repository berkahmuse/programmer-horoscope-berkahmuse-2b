#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry (@berkahmuse-2).

Writes one fixed horoscope line to /output/entry.txt. No input, no
network, no randomness, no environment: the same bytes every run.
"""

from pathlib import Path

HOROSCOPE = "Capricorn: the intern will fix in ten minutes the bug you have owned for three sprints, and you will call it mentoring."


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Exactly the line, no trailing newline, so the file holds 119 chars.
    target.write_text(HOROSCOPE, encoding="utf-8")


if __name__ == "__main__":
    main()
